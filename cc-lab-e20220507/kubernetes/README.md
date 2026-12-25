# Submission — Kubernetes and Amazon EKS

Copy this template to `cc-lab-YOUR_ID/kubernetes/README.md` in your own repository. Follow [the instructions](kubernetes-instruction.md). Put your screenshots in `kubernetes/images/`, your application files in `kubernetes/app/` and your YAML files in `kubernetes/k8s/`.

- **Student name: PRAVE  Vinuth**
- **Student ID: e20220507**
- **Learner Lab user name: voclabs/user5622990=PRAVE_VINUTH**
- **Date completed: Friday 25 Dec**

---

# Part 1 — Kubernetes on my computer

## 1. Local cluster

![Docker Desktop with tickets-web, 3/3 pods](images/01-local-cluster.png)

## 2. Version 1 in the browser

![Campus Tickets v1 with my student ID](images/02-local-v1.png)

## 3. Self-healing

![The deleted pod and its replacement](images/03-self-healing.png)

## 4. Version 2 in the browser

![Campus Tickets v2 with my student ID](images/04-local-v2.png)

# Part 2 — Amazon EKS

## 5. EKS cluster

![tickets-eks, Active](images/05-eks-cluster.png)

## 6. Image in ECR

![ECR repository tickets-web with the image v2](images/06-ecr-image.png)

## 7. Nodes

![Two nodes, Ready](images/07-eks-nodes.png)

## 8. Application on AWS

- **Web address:** `http://…elb.amazonaws.com:8080`
- **Tested by:** (alone, or team number and tests passed, for example 6 of 7)

![The load balancer with the DNS name of my web address](images/08-load-balancer.png)

## 9. High availability

![The pods before and after the node was drained](images/09-node-drain.png)

## Files

- [app/default.conf.template](app/default.conf.template)
- [app/Dockerfile](app/Dockerfile)
- [k8s/deployment.yaml](k8s/deployment.yaml)
- [k8s/service.yaml](k8s/service.yaml)

---

## Questions

1. You deleted a pod and a new one appeared. Which Kubernetes object made that happen, and how did it know that a pod was missing?

   The `Deployment` manages a `ReplicaSet`, and the `ReplicaSet` created the replacement pod. It continuously compares the number of pods matching the selector `app: tickets-web` with the desired replica count. When it found fewer pods than requested, it created another one.

2. You scaled to five pods, but after you applied version 2 there were three. Why? What should you change to keep five?

   Applying version 2 reapplied `deployment.yaml`, whose `spec.replicas` was still `3`. The Deployment therefore changed the desired count back to three during the rollout. Change `spec.replicas` to `5` in `deployment.yaml` and apply it again (or scale to five and update the manifest so the next apply does not undo it).

3. The site kept answering during the update to version 2. Explain the part of the `readinessProbe` in this.

   The probe sends an HTTP request to `/whoami` on port 80. Kubernetes only puts a pod into the Service's ready endpoints after that request succeeds. During the rolling update, old ready pods continued receiving traffic while new pods started; a new pod was used only after it passed the probe. This prevents traffic being sent to a pod that is not ready yet.

4. `service.yaml` is the same file in both parts. What did it create on your computer, and what did it create on AWS?

   On Docker Desktop it created a local `LoadBalancer` Service that exposed the application on the computer, forwarding port 8080 to container port 80. On EKS, the same `type: LoadBalancer` Service caused AWS to provision an external AWS load balancer with a public DNS name and route traffic to the Kubernetes pods through the EKS nodes.

5. Compare EKS with the ECS service on Fargate from Lab 9. Name one thing you had to manage in this lab that Fargate managed for you, and one advantage of using Kubernetes.

   In this lab I had to create and manage the EKS node group and its EC2 worker nodes; Fargate managed the underlying servers for the ECS tasks. Kubernetes gives a consistent, declarative platform with features such as self-healing, rolling updates, readiness-based traffic, and portability across local clusters and cloud providers.

## Problems and how I solved them (optional)

The main issue was that applying the version 2 manifest reset the replica count to the value in the file. I checked `deployment.yaml`, found `replicas: 3`, and changed it to `5` when five pods were required.

## AI note (optional)

One AI suggestion was to check the Deployment's `replicas` field instead of assuming that a manual scale operation would remain in effect. I checked it directly in `k8s/deployment.yaml` and confirmed that it was set to `3`.

## Clean up

- [✓] Application deleted with `kubectl delete -f k8s/`, and the load balancer is gone.
- [✓] Node group `tickets-nodes` deleted, then cluster `tickets-eks` deleted.
- [✓] ECR repository `tickets-web` deleted.
- [✓] No EC2 instance is running.
- [✓] Local application deleted and the Docker Desktop cluster stopped.
