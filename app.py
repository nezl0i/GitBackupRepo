import os
import json
import requests
from config import settings
from git import Repo
from git import Git
from loguru import logger


logger.add('logs/logs.log', level='DEBUG', format="{time} {level} {message}")

git_ssh_identity_file = os.path.expanduser('~/.ssh/id_rsa')
git_ssh_cmd = 'ssh -i %s' % git_ssh_identity_file

session = requests.Session()

response = session.get(url=settings.BASE_URL, auth=(settings.USER, settings.TOKEN), params=settings.PAGES).json()

logger.info(f"Всего репозиториев {len(response)}")

for repo in response:
    try:
        with Git().custom_environment(GIT_SSH_COMMAND=git_ssh_cmd):
             Repo.clone_from(repo["ssh_url"], f'GIT_REPO/{repo["name"]}')

        logger.info(f'Git clone repo {repo["name"]} - [OK]')
    except (Exception,) as e:

        logger.error(f'Git clone repo {repo["name"]} - [FAIL]')


with open('repos.json', 'w') as outfile:
    json.dump(response, outfile, indent=4)
