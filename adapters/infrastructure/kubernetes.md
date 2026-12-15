# Kubernetes infrastructure discovery

Use only an explicitly authorized context and namespace/resource scope. A current kubeconfig context is not itself authorization to scan every cluster or namespace.

Confirm identity and permitted context without printing kubeconfig credentials. Query relevant workload and service metadata through the connected API or `kubectl`. Use explicit context and namespace parameters. Inspect deployments/stateful sets, service routing, approved ingress/gateway resources, and image/version labels as applicable. Avoid secret objects, full environment values, and unrelated resources.

For example, after the exact identifiers are established, a host can use `kubectl --context <authorized-context> --namespace <authorized-namespace> get deployments,services -o json`. These placeholders must come from the authorized scope; do not run them literally or interpolate untrusted command text.

Record query time, namespace/account boundaries, supported resource kinds, pagination/chunking coverage, and access failures. Normalize workload identity and deployment image/version references. Match repositories only when the evidence supports the relationship.

A Helm chart or manifest read from source is `infrastructure_declared` evidence. A successful live API inventory is `infrastructure_live` evidence. They can disagree; retain the discrepancy.

Reference: [kubectl get](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/).
