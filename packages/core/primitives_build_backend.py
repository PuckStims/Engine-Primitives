from pathlib import Path
import base64,gzip,hashlib,io,tarfile,tomllib,zipfile

ROOT=Path(__file__).resolve().parent

def _project():
    return tomllib.loads((ROOT/"pyproject.toml").read_text(encoding="utf-8"))["project"]

def _dist_info():
    p=_project()
    return p["name"].replace("-","_")+"-"+p["version"]+".dist-info"

def _metadata():
    p=_project()
    lines=["Metadata-Version: 2.3","Name: "+p["name"],"Version: "+p["version"],
           "Summary: "+p.get("description",""),"Requires-Python: "+p.get("requires-python",">=3.11")]
    lines.extend("Requires-Dist: "+x for x in p.get("dependencies",[]))
    return "\n".join(lines)+"\n"

def _wheel_text():
    return "Wheel-Version: 1.0\nGenerator: engine-primitives-stdlib-backend\nRoot-Is-Purelib: true\nTag: py3-none-any\n"

def get_requires_for_build_wheel(config_settings=None):
    return []

def get_requires_for_build_sdist(config_settings=None):
    return []

def prepare_metadata_for_build_wheel(metadata_directory,config_settings=None):
    name=_dist_info()
    d=Path(metadata_directory)/name
    d.mkdir(parents=True,exist_ok=True)
    (d/"METADATA").write_text(_metadata(),encoding="utf-8")
    (d/"WHEEL").write_text(_wheel_text(),encoding="utf-8")
    return name

def build_wheel(wheel_directory,config_settings=None,metadata_directory=None):
    p=_project()
    filename=p["name"].replace("-","_")+"-"+p["version"]+"-py3-none-any.whl"
    out=Path(wheel_directory)/filename
    out.parent.mkdir(parents=True,exist_ok=True)
    dist=_dist_info()
    contents={}
    for file in sorted((ROOT/"src").rglob("*")):
        if file.is_file() and "__pycache__" not in file.parts and file.suffix in (".py",".json"):
            contents[file.relative_to(ROOT/"src").as_posix()]=file.read_bytes()
    contents[dist+"/METADATA"]=_metadata().encode()
    contents[dist+"/WHEEL"]=_wheel_text().encode()
    contents[dist+"/licenses/COPYRIGHT.txt"]=(ROOT/"COPYRIGHT.txt").read_bytes()
    if p.get("scripts"):
        lines=["[console_scripts]"]
        lines.extend(k+" = "+v for k,v in sorted(p["scripts"].items()))
        contents[dist+"/entry_points.txt"]=("\n".join(lines)+"\n").encode()
    records=[]
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for path,data in sorted(contents.items()):
            info=zipfile.ZipInfo(path,(1980,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o644 << 16
            z.writestr(info,data)
            digest=base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
            records.append(path+",sha256="+digest+","+str(len(data)))
        record=dist+"/RECORD"
        records.append(record+",,")
        info=zipfile.ZipInfo(record,(1980,1,1,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED
        info.external_attr=0o644 << 16
        z.writestr(info,("\n".join(records)+"\n").encode())
    return filename

def build_sdist(sdist_directory,config_settings=None):
    p=_project()
    name=p["name"].replace("-","_")+"-"+p["version"]
    out=Path(sdist_directory)/(name+".tar.gz")
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("wb") as raw, gzip.GzipFile(filename="",mode="wb",fileobj=raw,mtime=0) as zipped, tarfile.open(fileobj=zipped,mode="w") as tar:
        for file in sorted(ROOT.rglob("*")):
            if not file.is_file() or any(x in file.parts for x in ("__pycache__", ".pytest_cache", "build", "dist")):
                continue
            if file.relative_to(ROOT).parts[0] not in ("src","pyproject.toml","README.md","COPYRIGHT.txt","primitives_build_backend.py"):
                continue
            data=file.read_bytes()
            info=tarfile.TarInfo(name+"/"+file.relative_to(ROOT).as_posix())
            info.size=len(data);info.mtime=0;info.uid=0;info.gid=0;info.uname="";info.gname=""
            tar.addfile(info,io.BytesIO(data))
    return out.name
