# sdd-ml-template
A template for new SDD ML Projects

## Setup
```bash
project=[PROJECT_NAME_HERE]
```
```bash
git clone git@github.com:mrmatthewgriffiths/sdd-ml-template.git $project
cd $project
rm -fr .git
git init
sed -i '' -e "s/sdd-ml-template/$project/g" pyproject.toml
sed -i '' -e "s/Project Spcific/Project Spcific\ndata\/\nlogs\/\n/g" .gitignore
git submodule add git@github.com:mrmatthewgriffiths/sdd-ml-utils.git ./src/utils
uv sync
git add --all 
git commit -m 'First commit'
git branch -M main
git remote add origin git@github.com:mrmatthewgriffiths/$project && git push origin main
```

