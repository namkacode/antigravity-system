---
name: gitops-argocd-deployment
description: "Chuyên gia vận hành hạ tầng tự động GitOps theo chuẩn Cloud Native Computing Foundation (CNCF) sử dụng ArgoCD và Kubernetes. Tự động đồng bộ ứng dụng, tự phục hồi lỗi lệch cấu hình (Self-healing drift) và triển khai không gián đoạn (Zero-downtime Rollout)."
risk: none
source: "CNCF / ArgoCD official documentation"
date_added: "2026-11-07"
---

# GITOPS & ARGOCD AUTOMATED DEPLOYMENT (`gitops-argocd-deployment`)

> **Nguồn tài liệu chuẩn:** Tuân thủ chuẩn triển khai chính thức của [Cloud Native Computing Foundation (CNCF)](https://www.cncf.io/) và [ArgoCD Project](https://argo-cd.readthedocs.io/).

---

## 1. NGUYÊN TẮC GITOPS CHUẨN DOANH NGHIỆP

1. **Git là nguồn chân lý duy nhất (Git as Single Source of Truth):** Toàn bộ trạng thái cụm Kubernetes (số lượng pod, biến môi trường, domain) được khai báo bằng file YAML trên repository.
2. **Kéo tự động (Pull-based Continuous Deployment):** ArgoCD agent chạy bên trong cụm máy chủ liên tục theo dõi repository, tự động kéo bản cập nhật về thay vì mở cổng tiếp nhận push từ bên ngoài.
3. **Tự phục hồi lỗi lệch trạng thái (Self-Healing & Drift Detection):** Nếu ai đó sửa thủ công trên máy chủ, ArgoCD tự động ghi đè lại đúng chuẩn từ Git.

---

## 2. KHAI BÁO ỨNG DỤNG ARGOCD APPLICATION CRD

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: ecom-production-app
  namespace: argocd
  finalizers:
    - resources-finalizer.argocd.argoproj.io
spec:
  project: default
  source:
    repoURL: 'https://github.com/your-org/ecom-k8s-manifests.git'
    targetRevision: main
    path: overlays/production
  destination:
    server: 'https://kubernetes.default.svc'
    namespace: production
  syncPolicy:
    automated:
      prune: true       # Tự động xóa tài nguyên không còn trong Git
      selfHeal: true    # Tự động đồng bộ lại khi cụm bị sửa trái phép
    syncOptions:
      - CreateNamespace=true
      - PruneLast=true
    retry:
      limit: 5
      backoff:
        duration: 5s
        factor: 2
        maxDuration: 3m
```

---

## 3. QUY TRÌNH ROLLBACK 1-CLICK KHI CÓ SỰ CỐ

Khi phiên bản mới phát sinh lỗi nghiêm trọng:
1. `git revert <commit_hash>` trên nhánh `main`.
2. Đẩy commit lên GitHub.
3. Trong vòng 15 giây, ArgoCD tự động đưa toàn bộ cụm máy chủ trở về phiên bản an toàn trước đó mà không làm rớt kết nối của khách hàng.
