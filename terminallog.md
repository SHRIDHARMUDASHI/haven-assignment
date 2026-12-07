root@DESKTOP-J6TUPEK:~# ll
total 72
drwx------  7 root root  4096 Dec  7 03:21 ./
drwxr-xr-x 20 root root  4096 Dec  7 02:35 ../
-rw-------  1 root root 16135 Dec  7 02:38 .bash_history
-rw-r--r--  1 root root  3106 Apr 20  2026 .bashrc
drwx------  3 root root  4096 Dec  6 12:43 .cache/
drwxr-xr-x  4 root root  4096 Dec  6 12:44 .docker/
drwxr-xr-x  3 root root  4096 Dec  7 03:07 .kube/
-rw-------  1 root root    20 Dec  6 13:00 .lesshst
-rw-r--r--  1 root root     0 Dec  7 02:35 .motd_shown
-rw-r--r--  1 root root   132 Apr 20  2026 .profile
drwx------  3 root root  4096 Dec  7 03:30 .ssh/
-rw-------  1 root root 15288 Dec  7 02:52 .viminfo
drwxr-xr-x  3 root root  4096 Dec  7 03:21 haven-assignment/
root@DESKTOP-J6TUPEK:~# ll
total 72
drwx------  7 root root  4096 Dec  7 03:21 ./
drwxr-xr-x 20 root root  4096 Dec  7 02:35 ../
-rw-------  1 root root 16135 Dec  7 02:38 .bash_history
-rw-r--r--  1 root root  3106 Apr 20  2026 .bashrc
drwx------  3 root root  4096 Dec  6 12:43 .cache/
drwxr-xr-x  4 root root  4096 Dec  6 12:44 .docker/
drwxr-xr-x  3 root root  4096 Dec  7 03:07 .kube/
-rw-------  1 root root    20 Dec  6 13:00 .lesshst
-rw-r--r--  1 root root     0 Dec  7 02:35 .motd_shown
-rw-r--r--  1 root root   132 Apr 20  2026 .profile
drwx------  3 root root  4096 Dec  7 03:30 .ssh/
-rw-------  1 root root 15288 Dec  7 02:52 .viminfo
drwxr-xr-x  3 root root  4096 Dec  7 03:21 haven-assignment/
root@DESKTOP-J6TUPEK:~# git clone https://github.com/ajackus/haven-infra-assessment.git
Cloning into 'haven-infra-assessment'...
remote: Enumerating objects: 66, done.
remote: Counting objects: 100% (50/50), done.
remote: Compressing objects: 100% (38/38), done.
remote: Total 66 (delta 7), reused 33 (delta 6), pack-reused 16 (from 1)
Receiving objects: 100% (66/66), 19.12 KiB | 932.00 KiB/s, done.
Resolving deltas: 100% (7/7), done.
root@DESKTOP-J6TUPEK:~# ll
total 76
drwx------  8 root root  4096 Dec  7 03:48 ./
drwxr-xr-x 20 root root  4096 Dec  7 02:35 ../
-rw-------  1 root root 16135 Dec  7 02:38 .bash_history
-rw-r--r--  1 root root  3106 Apr 20  2026 .bashrc
drwx------  3 root root  4096 Dec  6 12:43 .cache/
drwxr-xr-x  4 root root  4096 Dec  6 12:44 .docker/
drwxr-xr-x  3 root root  4096 Dec  7 03:07 .kube/
-rw-------  1 root root    20 Dec  6 13:00 .lesshst
-rw-r--r--  1 root root     0 Dec  7 02:35 .motd_shown
-rw-r--r--  1 root root   132 Apr 20  2026 .profile
drwx------  3 root root  4096 Dec  7 03:30 .ssh/
-rw-------  1 root root 15288 Dec  7 02:52 .viminfo
drwxr-xr-x  3 root root  4096 Dec  7 03:21 haven-assignment/
drwxr-xr-x 11 root root  4096 Dec  7 03:48 haven-infra-assessment/
root@DESKTOP-J6TUPEK:~# cd haven-infra-assessment/
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# ll
total 68
drwxr-xr-x 11 root root 4096 Dec  7 03:48 ./
drwx------  8 root root 4096 Dec  7 03:48 ../
drwxr-xr-x  2 root root 4096 Dec  7 03:48 .ai-conversations/
drwxr-xr-x  7 root root 4096 Dec  7 03:48 .git/
drwxr-xr-x  3 root root 4096 Dec  7 03:48 .github/
-rw-r--r--  1 root root   83 Dec  7 03:48 .gitignore
-rw-r--r--  1 root root  353 Dec  7 03:48 ASK.md
-rw-r--r--  1 root root  666 Dec  7 03:48 B0.md
-rw-r--r--  1 root root  529 Dec  7 03:48 DESIGN_NOTES.md
-rw-r--r--  1 root root 2161 Dec  7 03:48 README.md
drwxr-xr-x  2 root root 4096 Dec  7 03:48 app/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 fixtures/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 k8s/
-rw-r--r--  1 root root   12 Dec  7 03:48 requirements.txt
drwxr-xr-x  2 root root 4096 Dec  7 03:48 scripts/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 service/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 tests/
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# pwd
/root/haven-infra-assessment
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# cp -r /root/haven-assignment/
cp: missing destination file operand after '/root/haven-assignment/'
Try 'cp --help' for more information.
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# cp -R /root/haven-assignment/
cp: missing destination file operand after '/root/haven-assignment/'
Try 'cp --help' for more information.
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# ll
total 68
drwxr-xr-x 11 root root 4096 Dec  7 03:48 ./
drwx------  8 root root 4096 Dec  7 03:48 ../
drwxr-xr-x  2 root root 4096 Dec  7 03:48 .ai-conversations/
drwxr-xr-x  7 root root 4096 Dec  7 03:48 .git/
drwxr-xr-x  3 root root 4096 Dec  7 03:48 .github/
-rw-r--r--  1 root root   83 Dec  7 03:48 .gitignore
-rw-r--r--  1 root root  353 Dec  7 03:48 ASK.md
-rw-r--r--  1 root root  666 Dec  7 03:48 B0.md
-rw-r--r--  1 root root  529 Dec  7 03:48 DESIGN_NOTES.md
-rw-r--r--  1 root root 2161 Dec  7 03:48 README.md
drwxr-xr-x  2 root root 4096 Dec  7 03:48 app/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 fixtures/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 k8s/
-rw-r--r--  1 root root   12 Dec  7 03:48 requirements.txt
drwxr-xr-x  2 root root 4096 Dec  7 03:48 scripts/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 service/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 tests/
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# cp * -r /root/haven-assignment/
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# ll
total 68
drwxr-xr-x 11 root root 4096 Dec  7 03:48 ./
drwx------  8 root root 4096 Dec  7 03:48 ../
drwxr-xr-x  2 root root 4096 Dec  7 03:48 .ai-conversations/
drwxr-xr-x  7 root root 4096 Dec  7 03:48 .git/
drwxr-xr-x  3 root root 4096 Dec  7 03:48 .github/
-rw-r--r--  1 root root   83 Dec  7 03:48 .gitignore
-rw-r--r--  1 root root  353 Dec  7 03:48 ASK.md
-rw-r--r--  1 root root  666 Dec  7 03:48 B0.md
-rw-r--r--  1 root root  529 Dec  7 03:48 DESIGN_NOTES.md
-rw-r--r--  1 root root 2161 Dec  7 03:48 README.md
drwxr-xr-x  2 root root 4096 Dec  7 03:48 app/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 fixtures/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 k8s/
-rw-r--r--  1 root root   12 Dec  7 03:48 requirements.txt
drwxr-xr-x  2 root root 4096 Dec  7 03:48 scripts/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 service/
drwxr-xr-x  2 root root 4096 Dec  7 03:48 tests/
root@DESKTOP-J6TUPEK:~/haven-infra-assessment# cd ..
root@DESKTOP-J6TUPEK:~# cd haven-assignment/
root@DESKTOP-J6TUPEK:~/haven-assignment# ll
total 56
drwxr-xr-x 9 root root 4096 Dec  7 03:49 ./
drwx------ 8 root root 4096 Dec  7 03:48 ../
drwxr-xr-x 7 root root 4096 Dec  7 03:30 .git/
-rw-r--r-- 1 root root  353 Dec  7 03:49 ASK.md
-rw-r--r-- 1 root root  666 Dec  7 03:49 B0.md
-rw-r--r-- 1 root root  529 Dec  7 03:49 DESIGN_NOTES.md
-rw-r--r-- 1 root root 2161 Dec  7 03:49 README.md
drwxr-xr-x 2 root root 4096 Dec  7 03:49 app/
drwxr-xr-x 2 root root 4096 Dec  7 03:49 fixtures/
drwxr-xr-x 2 root root 4096 Dec  7 03:49 k8s/
-rw-r--r-- 1 root root   12 Dec  7 03:49 requirements.txt
drwxr-xr-x 2 root root 4096 Dec  7 03:49 scripts/
drwxr-xr-x 2 root root 4096 Dec  7 03:49 service/
drwxr-xr-x 2 root root 4096 Dec  7 03:49 tests/
root@DESKTOP-J6TUPEK:~/haven-assignment# python3 -m venv .venv && source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
Collecting pytest>=8.0 (from -r requirements.txt (line 1))
  Using cached pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Collecting iniconfig>=2 (from pytest>=8.0->-r requirements.txt (line 1))
  Using cached iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Collecting packaging>=24 (from pytest>=8.0->-r requirements.txt (line 1))
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
Collecting pluggy<2,>=1.6 (from pytest>=8.0->-r requirements.txt (line 1))
  Using cached pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Collecting pygments>=2.15 (from pytest>=8.0->-r requirements.txt (line 1))
  Using cached pygments-2.21.0-py3-none-any.whl.metadata (2.5 kB)
Using cached pytest-9.2.0-py3-none-any.whl (411 kB)
Using cached pluggy-1.7.0-py3-none-any.whl (27 kB)
Using cached iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Using cached packaging-26.4-py3-none-any.whl (140 kB)
Using cached pygments-2.21.0-py3-none-any.whl (1.3 MB)
Installing collected packages: pygments, pluggy, packaging, iniconfig, pytest
Successfully installed iniconfig-2.3.1 packaging-26.4 pluggy-1.7.0 pygments-2.21.0 pytest-9.2.0
=================================================================== test session starts ====================================================================
platform linux -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: /root/haven-assignment
collected 0 items

================================================================== no tests ran in 0.04s ===================================================================
(.venv) root@DESKTOP-J6TUPEK:~/haven-assignment# exit
logout
ubuntu@DESKTOP-J6TUPEK:~$ sudo -i
[sudo: authenticate] Password:
root@DESKTOP-J6TUPEK:~# cd haven-assignment/
root@DESKTOP-J6TUPEK:~/haven-assignment# ll
total 64
drwxr-xr-x 11 root root 4096 Dec  7 03:50 ./
drwx------  8 root root 4096 Dec  7 03:48 ../
drwxr-xr-x  7 root root 4096 Dec  7 03:30 .git/
drwxr-xr-x  3 root root 4096 Dec  7 03:50 .pytest_cache/
drwxr-xr-x  5 root root 4096 Dec  7 03:50 .venv/
-rw-r--r--  1 root root  353 Dec  7 03:49 ASK.md
-rw-r--r--  1 root root  666 Dec  7 03:49 B0.md
-rw-r--r--  1 root root  529 Dec  7 03:49 DESIGN_NOTES.md
-rw-r--r--  1 root root 2161 Dec  7 03:49 README.md
drwxr-xr-x  3 root root 4096 Dec  7 03:50 app/
drwxr-xr-x  2 root root 4096 Dec  7 03:49 fixtures/
drwxr-xr-x  2 root root 4096 Dec  7 03:49 k8s/
-rw-r--r--  1 root root   12 Dec  7 03:49 requirements.txt
drwxr-xr-x  3 root root 4096 Dec  7 03:50 scripts/
drwxr-xr-x  2 root root 4096 Dec  7 03:49 service/
drwxr-xr-x  3 root root 4096 Dec  7 03:50 tests/
root@DESKTOP-J6TUPEK:~/haven-assignment# kind create cluster --name haven
Creating cluster "haven" ...
 ✓ Ensuring node image (kindest/node:v1.37.0) 🖼️
 ✓ Preparing nodes 📦
 ✓ Writing configuration 📜
 ✓ Starting control-plane 🕹️
 ✓ Installing CNI 🔌
 ✓ Installing StorageClass 💾
Set kubectl context to "kind-haven"
You can now use your cluster with:

kubectl cluster-info --context kind-haven

Thanks for using kind! 😊
root@DESKTOP-J6TUPEK:~/haven-assignment# scripts/verify_b0.sh
[+] Building 14.9s (8/8) FINISHED                                                                                                            docker:default
 => [internal] load build definition from Dockerfile                                                                                                   0.1s
 => => transferring dockerfile: 122B                                                                                                                   0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                    4.1s
 => [internal] load .dockerignore                                                                                                                      0.1s
 => => transferring context: 2B                                                                                                                        0.0s
 => [1/3] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              9.1s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              0.1s
 => => sha256:286d8c291daa64125703b22c3d009462bcae0b630eaa16ad5b934502c4917233 248B / 248B                                                             0.4s
 => => sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712 12.12MB / 12.12MB                                                       7.3s
 => => sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6 1.29MB / 1.29MB                                                         2.1s
 => => sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861 29.84MB / 29.84MB                                                       4.2s
 => => extracting sha256:40748add9f4f6f944f334cbfc286590d6e93f60fb06f6ee7ffa1b894080ad861                                                              1.5s
 => => extracting sha256:30cf67d7101c07c55eef20970bc403fbde5f8600c2c4c38b4881a2da4fffb0b6                                                              0.2s
 => => extracting sha256:e3e428093f5e80791498526d73a46eabf0e69575dc10897cf47aa99120e41712                                                              1.5s
 => => extracting sha256:286d8c291daa64125703b22c3d009462bcae0b630eaa16ad5b934502c4917233                                                              0.0s
 => [internal] load build context                                                                                                                      0.1s
 => => transferring context: 2.94kB                                                                                                                    0.0s
 => [2/3] WORKDIR /app                                                                                                                                 0.3s
 => [3/3] COPY app.py .                                                                                                                                0.1s
 => exporting to image                                                                                                                                 0.7s
 => => exporting layers                                                                                                                                0.3s
 => => exporting manifest sha256:206c9e9330a8114cd8b4893d2dd6e455a213d7992c0296ec02685980b9fd8289                                                      0.0s
 => => exporting config sha256:b35b1bb2cade442a3fad79a0bfc9d4b367f8fb95bec9dbc4fe19597fd1725f5d                                                        0.0s
 => => exporting attestation manifest sha256:6e017e7a400acf082fa38b849e92d818556eb932361eeabffd91a133c4448b3e                                          0.0s
 => => exporting manifest list sha256:5734b5293260a7b8ae7515f93f3c16c3d7bbb81e965508c4d77a026b42065e81                                                 0.0s
 => => naming to docker.io/haven/photo-api:dev                                                                                                         0.0s
 => => unpacking to docker.io/haven/photo-api:dev                                                                                                      0.1s
Image: "haven/photo-api:dev" with ID "sha256:5734b5293260a7b8ae7515f93f3c16c3d7bbb81e965508c4d77a026b42065e81" not yet present on node "haven-control-plane", loading...
namespace/haven created
configmap/haven-config created
deployment.apps/photo-api created
service/photo-api created
serviceaccount/photo-api created
Waiting for deployment "photo-api" rollout to finish: 0 of 1 updated replicas are available...
error: timed out waiting for the condition
root@DESKTOP-J6TUPEK:~/haven-assignment# docker build -t haven/photo-api:dev service/
[+] Building 2.6s (8/8) FINISHED                                                                                                             docker:default
 => [internal] load build definition from Dockerfile                                                                                                   0.0s
 => => transferring dockerfile: 122B                                                                                                                   0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                    2.0s
 => [internal] load .dockerignore                                                                                                                      0.0s
 => => transferring context: 2B                                                                                                                        0.0s
 => [1/3] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              0.1s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              0.1s
 => [internal] load build context                                                                                                                      0.0s
 => => transferring context: 28B                                                                                                                       0.0s
 => CACHED [2/3] WORKDIR /app                                                                                                                          0.0s
 => CACHED [3/3] COPY app.py .                                                                                                                         0.0s
 => exporting to image                                                                                                                                 0.2s
 => => exporting layers                                                                                                                                0.0s
 => => exporting manifest sha256:206c9e9330a8114cd8b4893d2dd6e455a213d7992c0296ec02685980b9fd8289                                                      0.0s
 => => exporting config sha256:b35b1bb2cade442a3fad79a0bfc9d4b367f8fb95bec9dbc4fe19597fd1725f5d                                                        0.0s
 => => exporting attestation manifest sha256:784cbf4099ba887894b888b24c45f0c1823ee91586f6ea9206bd111be53a85fc                                          0.0s
 => => exporting manifest list sha256:f40805455965fbb63327fa5733fbf0e5952d8f6f5109ebbc00ed5b6678aedf66                                                 0.0s
 => => naming to docker.io/haven/photo-api:dev                                                                                                         0.0s
 => => unpacking to docker.io/haven/photo-api:dev                                                                                                      0.0s
root@DESKTOP-J6TUPEK:~/haven-assignment# kind load docker-image haven/photo-api:dev --name haven
Image: "haven/photo-api:dev" with ID "sha256:f40805455965fbb63327fa5733fbf0e5952d8f6f5109ebbc00ed5b6678aedf66" not yet present on node "haven-control-plane", loading...
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl apply -f k8s/
namespace/haven unchanged
configmap/haven-config unchanged
deployment.apps/photo-api unchanged
service/photo-api unchanged
serviceaccount/photo-api unchanged
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS             RESTARTS      AGE
photo-api-79bbb4455c-kqn27   0/1     CrashLoopBackOff   5 (18s ago)   4m54s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS             RESTARTS      AGE
photo-api-79bbb4455c-kqn27   0/1     CrashLoopBackOff   5 (41s ago)   5m17s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS             RESTARTS      AGE
photo-api-79bbb4455c-kqn27   0/1     CrashLoopBackOff   5 (43s ago)   5m19s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS             RESTARTS      AGE
photo-api-79bbb4455c-kqn27   0/1     CrashLoopBackOff   5 (44s ago)   5m20s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS             RESTARTS      AGE
photo-api-79bbb4455c-kqn27   0/1     CrashLoopBackOff   5 (72s ago)   5m48s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-79bbb4455c-kqn27
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.6
Start Time:       Mon, 07 Dec 2026 03:51:33 +0000
Labels:           app=photo-api
                  pod-template-hash=79bbb4455c
Annotations:      <none>
Status:           Running
IP:               10.244.0.5
IPs:
  IP:           10.244.0.5
Controlled By:  ReplicaSet/photo-api-79bbb4455c
Containers:
  photo-api:
    Container ID:   containerd://347e5f466acf448d6eb3d6c37cb4d67db737ae2d5d0ed46b6cef4f778cdc7eda
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-07@sha256:2464e0da8f47eb5ab164fa33b6934e655d417b98c030be2b56cf490e0fd162fb
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Mon, 07 Dec 2026 03:57:28 +0000
    Last State:     Terminated
      Reason:       Error
      Exit Code:    137
      Started:      Mon, 07 Dec 2026 03:55:23 +0000
      Finished:     Mon, 07 Dec 2026 03:56:08 +0000
    Ready:          False
    Restart Count:  6
    Liveness:       http-get http://:8080/health delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/health delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-s5d2s (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True
  Initialized                 True
  Ready                       False
  ContainersReady             False
  PodScheduled                True
Volumes:
  kube-api-access-s5d2s:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age                    From               Message
  ----     ------     ----                   ----               -------
  Normal   Scheduled  6m6s                   default-scheduler  Successfully assigned haven/photo-api-79bbb4455c-kqn27 to haven-control-plane
  Warning  Unhealthy  5m1s (x6 over 5m56s)   kubelet            spec.containers{photo-api}: Liveness probe failed: HTTP probe failed with statuscode: 404
  Warning  Unhealthy  4m51s (x16 over 6m5s)  kubelet            spec.containers{photo-api}: Readiness probe failed: HTTP probe failed with statuscode: 404
  Normal   Started    2m16s (x6 over 6m5s)   kubelet            spec.containers{photo-api}: Container started
  Normal   Killing    2m1s (x6 over 5m46s)   kubelet            spec.containers{photo-api}: Container photo-api failed liveness probe, will be restarted
  Normal   Pulled     11s (x7 over 6m6s)     kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    11s (x7 over 6m6s)     kubelet            spec.containers{photo-api}: Container created
  Warning  Unhealthy  11s (x10 over 6m5s)    kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.5:8080/health": dial tcp 10.244.0.5:8080: connect: connection refused
root@DESKTOP-J6TUPEK:~/haven-assignment# kind delete cluster --name haven
Deleting cluster "haven" ...
Deleted nodes: ["haven-control-plane"]
root@DESKTOP-J6TUPEK:~/haven-assignment# cd k8s/
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# ll
total 28
drwxr-xr-x  2 root root 4096 Dec  7 03:49 ./
drwxr-xr-x 11 root root 4096 Dec  7 03:50 ../
-rw-r--r--  1 root root   55 Dec  7 03:49 00-namespace.yaml
-rw-r--r--  1 root root  129 Dec  7 03:49 configmap.yaml
-rw-r--r--  1 root root  727 Dec  7 03:49 deployment.yaml
-rw-r--r--  1 root root  160 Dec  7 03:49 service.yaml
-rw-r--r--  1 root root   83 Dec  7 03:49 serviceaccount.yaml
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# vi service.yaml
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# cd ..
root@DESKTOP-J6TUPEK:~/haven-assignment# cd service/
root@DESKTOP-J6TUPEK:~/haven-assignment/service# ll
total 16
drwxr-xr-x  2 root root 4096 Dec  7 03:49 ./
drwxr-xr-x 11 root root 4096 Dec  7 03:50 ../
-rw-r--r--  1 root root   85 Dec  7 03:49 Dockerfile
-rw-r--r--  1 root root 2904 Dec  7 03:49 app.py
root@DESKTOP-J6TUPEK:~/haven-assignment/service# cd ..
root@DESKTOP-J6TUPEK:~/haven-assignment# cd k8s/
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# ll
total 28
drwxr-xr-x  2 root root 4096 Dec  7 04:00 ./
drwxr-xr-x 11 root root 4096 Dec  7 03:50 ../
-rw-r--r--  1 root root   55 Dec  7 03:49 00-namespace.yaml
-rw-r--r--  1 root root  129 Dec  7 03:49 configmap.yaml
-rw-r--r--  1 root root  727 Dec  7 03:49 deployment.yaml
-rw-r--r--  1 root root  160 Dec  7 04:00 service.yaml
-rw-r--r--  1 root root   83 Dec  7 03:49 serviceaccount.yaml
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# vi deployment.yaml
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# cd ..
root@DESKTOP-J6TUPEK:~/haven-assignment# kind create cluster --name haven
Creating cluster "haven" ...
 ✓ Ensuring node image (kindest/node:v1.37.0) 🖼️
 ✓ Preparing nodes 📦
 ✓ Writing configuration 📜
 ✓ Starting control-plane 🕹️
 ✓ Installing CNI 🔌
 ✓ Installing StorageClass 💾
Set kubectl context to "kind-haven"
You can now use your cluster with:

kubectl cluster-info --context kind-haven

Have a nice day! 👋
root@DESKTOP-J6TUPEK:~/haven-assignment# docker build -t haven/photo-api:dev service/
[+] Building 2.9s (8/8) FINISHED                                                                                                             docker:default
 => [internal] load build definition from Dockerfile                                                                                                   0.1s
 => => transferring dockerfile: 122B                                                                                                                   0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                    2.1s
 => [internal] load .dockerignore                                                                                                                      0.0s
 => => transferring context: 2B                                                                                                                        0.0s
 => [1/3] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              0.1s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                              0.1s
 => [internal] load build context                                                                                                                      0.0s
 => => transferring context: 28B                                                                                                                       0.0s
 => CACHED [2/3] WORKDIR /app                                                                                                                          0.0s
 => CACHED [3/3] COPY app.py .                                                                                                                         0.0s
 => exporting to image                                                                                                                                 0.3s
 => => exporting layers                                                                                                                                0.0s
 => => exporting manifest sha256:206c9e9330a8114cd8b4893d2dd6e455a213d7992c0296ec02685980b9fd8289                                                      0.0s
 => => exporting config sha256:b35b1bb2cade442a3fad79a0bfc9d4b367f8fb95bec9dbc4fe19597fd1725f5d                                                        0.0s
 => => exporting attestation manifest sha256:d2f47f219f342fc02b97700e65254c169ce078dd79c9d0181bc2d40855e51675                                          0.0s
 => => exporting manifest list sha256:2406cce05197efe04cd7ab13c11662d6ae3c2af205c0512a3c9665584795a7e3                                                 0.1s
 => => naming to docker.io/haven/photo-api:dev                                                                                                         0.0s
 => => unpacking to docker.io/haven/photo-api:dev                                                                                                      0.0s
root@DESKTOP-J6TUPEK:~/haven-assignment# kind load docker-image haven/photo-api:dev --name haven
Image: "haven/photo-api:dev" with ID "sha256:2406cce05197efe04cd7ab13c11662d6ae3c2af205c0512a3c9665584795a7e3" not yet present on node "haven-control-plane", loading...
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl apply -f k8s/
namespace/haven created
configmap/haven-config created
deployment.apps/photo-api created
service/photo-api created
serviceaccount/photo-api created
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS    RESTARTS   AGE
photo-api-55fcf8c694-st4k9   0/1     Running   0          8s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-55fcf8c694-st4k9
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.6
Start Time:       Mon, 07 Dec 2026 04:04:22 +0000
Labels:           app=photo-api
                  pod-template-hash=55fcf8c694
Annotations:      <none>
Status:           Running
IP:               10.244.0.5
IPs:
  IP:           10.244.0.5
Controlled By:  ReplicaSet/photo-api-55fcf8c694
Containers:
  photo-api:
    Container ID:   containerd://1bd330b1909811ce73eff2e00ce6a663928027510587cca7ccd7b890224f04f4
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-07@sha256:8b024b2daffd50f650e2b4f82683b7858118d9d840597889edd0ce2496f64c4c
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Mon, 07 Dec 2026 04:04:23 +0000
    Ready:          False
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-72vkz (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True
  Initialized                 True
  Ready                       False
  ContainersReady             False
  PodScheduled                True
Volumes:
  kube-api-access-72vkz:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age                From               Message
  ----     ------     ----               ----               -------
  Normal   Scheduled  26s                default-scheduler  Successfully assigned haven/photo-api-55fcf8c694-st4k9 to haven-control-plane
  Normal   Pulled     26s                kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    26s                kubelet            spec.containers{photo-api}: Container created
  Normal   Started    25s                kubelet            spec.containers{photo-api}: Container started
  Warning  Unhealthy  25s (x2 over 25s)  kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.5:8080/ready": dial tcp 10.244.0.5:8080: connect: connection refused
  Warning  Unhealthy  5s (x4 over 20s)   kubelet            spec.containers{photo-api}: Readiness probe failed: HTTP probe failed with statuscode: 503
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven get pods
NAME                         READY   STATUS    RESTARTS   AGE
photo-api-55fcf8c694-st4k9   0/1     Running   0          3m16s
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-55fcf8c694-st4k9
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.6
Start Time:       Mon, 07 Dec 2026 04:04:22 +0000
Labels:           app=photo-api
                  pod-template-hash=55fcf8c694
Annotations:      <none>
Status:           Running
IP:               10.244.0.5
IPs:
  IP:           10.244.0.5
Controlled By:  ReplicaSet/photo-api-55fcf8c694
Containers:
  photo-api:
    Container ID:   containerd://1bd330b1909811ce73eff2e00ce6a663928027510587cca7ccd7b890224f04f4
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-07@sha256:8b024b2daffd50f650e2b4f82683b7858118d9d840597889edd0ce2496f64c4c
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Mon, 07 Dec 2026 04:04:23 +0000
    Ready:          False
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-72vkz (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True
  Initialized                 True
  Ready                       False
  ContainersReady             False
  PodScheduled                True
Volumes:
  kube-api-access-72vkz:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age                     From               Message
  ----     ------     ----                    ----               -------
  Normal   Scheduled  4m5s                    default-scheduler  Successfully assigned haven/photo-api-55fcf8c694-st4k9 to haven-control-plane
  Normal   Pulled     4m5s                    kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    4m5s                    kubelet            spec.containers{photo-api}: Container created
  Normal   Started    4m4s                    kubelet            spec.containers{photo-api}: Container started
  Warning  Unhealthy  4m4s (x2 over 4m4s)     kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.5:8080/ready": dial tcp 10.244.0.5:8080: connect: connection refused
  Warning  Unhealthy  2m10s (x23 over 3m59s)  kubelet            spec.containers{photo-api}: Readiness probe failed: HTTP probe failed with statuscode: 503
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl logs -n haven photo-api-55fcf8c694-st4k9 --tail=100
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
config load failed: HTTP 403 from the Kubernetes API: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"configmaps \"haven-config\" is forbidden: User \"system:serviceaccount:haven:photo-api\" cannot get resource \"configmaps\" in API group \"\" in the namespace \"haven\"","reason":"Forbidden","details":{"name":"haven-config","kind":"configmaps"},"code":403}

10.244.0.1 "GET /ready HTTP/1.1" 503 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
root@DESKTOP-J6TUPEK:~/haven-assignment# cd k8s/
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# vi photo-api-rbac.yaml
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# cd ..
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl apply -f photo-api-rbac.yaml
error: the path "photo-api-rbac.yaml" does not exist
root@DESKTOP-J6TUPEK:~/haven-assignment# cd k8s/
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# kubectl apply -f photo-api-rbac.yaml
role.rbac.authorization.k8s.io/photo-api-configmap-reader created
rolebinding.rbac.authorization.k8s.io/photo-api-configmap-reader-binding created
root@DESKTOP-J6TUPEK:~/haven-assignment/k8s# cd ..
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl auth can-i get configmaps/haven-config \
  -n haven \
  --as=system:serviceaccount:haven:photo-api
yes
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl rollout restart deployment/photo-api -n haven
# Or, if it is not managed by a Deployment named photo-api:
kubectl delete pod -n haven photo-api-55fcf8c694-st4k9
deployment.apps/photo-api restarted
pod "photo-api-55fcf8c694-st4k9" deleted from haven namespace
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl get pods -n haven -w
NAME                        READY   STATUS    RESTARTS   AGE
photo-api-8467dd456-srpqh   1/1     Running   0          49s
^Croot@DESKTOP-J6TUPEK:~/haven-assignmentkubectl -n haven describe pod -l app=photo-api
Name:             photo-api-8467dd456-srpqh
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.6
Start Time:       Mon, 07 Dec 2026 04:11:42 +0000
Labels:           app=photo-api
                  pod-template-hash=8467dd456
Annotations:      kubectl.kubernetes.io/restartedAt: 2026-12-07T04:11:41Z
Status:           Running
IP:               10.244.0.6
IPs:
  IP:           10.244.0.6
Controlled By:  ReplicaSet/photo-api-8467dd456
Containers:
  photo-api:
    Container ID:   containerd://859cc97199f3c3f8bf71315a7f11c3968419eafe2f5d39c93b28b1ab89fa1438
    Image:          haven/photo-api:dev
    Image ID:       docker.io/library/import-2026-12-07@sha256:8b024b2daffd50f650e2b4f82683b7858118d9d840597889edd0ce2496f64c4c
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Mon, 07 Dec 2026 04:11:43 +0000
    Ready:          True
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s successThreshold=1 failureThreshold=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-lz6fj (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True
  Initialized                 True
  Ready                       True
  ContainersReady             True
  PodScheduled                True
Volumes:
  kube-api-access-lz6fj:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age   From               Message
  ----     ------     ----  ----               -------
  Normal   Scheduled  66s   default-scheduler  Successfully assigned haven/photo-api-8467dd456-srpqh to haven-control-plane
  Normal   Pulled     66s   kubelet            spec.containers{photo-api}: Container image "haven/photo-api:dev" already present on machine and can be accessed by the pod
  Normal   Created    65s   kubelet            spec.containers{photo-api}: Container created
  Normal   Started    65s   kubelet            spec.containers{photo-api}: Container started
  Warning  Unhealthy  65s   kubelet            spec.containers{photo-api}: Readiness probe failed: Get "http://10.244.0.6:8080/ready": dial tcp 10.244.0.6:8080: connect: connection refused
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl get pods -n haven
kubectl logs -n haven photo-api-8467dd456-srpqh --tail=100
NAME                        READY   STATUS    RESTARTS   AGE
photo-api-8467dd456-srpqh   1/1     Running   0          105s
photo-api listening on 8080
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
10.244.0.1 "GET /healthz HTTP/1.1" 200 -
10.244.0.1 "GET /ready HTTP/1.1" 200 -
root@DESKTOP-J6TUPEK:~/haven-assignment# kubectl -n haven port-forward svc/photo-api 8080:80
Forwarding from 127.0.0.1:8080 -> 8080
Forwarding from [::1]:8080 -> 8080
Handling connection for 8080
Handling connection for 8080
Handling connection for 8080
Handling connection for 8080
Handling connection for 8080
^Croot@DESKTOP-J6TUPEK:~/haven-assignment#
