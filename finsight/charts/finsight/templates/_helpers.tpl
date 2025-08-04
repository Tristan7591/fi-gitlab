{{/* Standard labels */}}
{{- define "finsight.labels" -}}
app.kubernetes.io/name: {{ include "finsight.name" . }}
helm.sh/chart: {{ .Chart.Name }}-{{ .Chart.Version }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Chart.AppVersion }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/* fullname */}}
{{- define "finsight.fullname" -}}
{{ .Release.Name }}-{{ .Chart.Name }}
{{- end }}

{{/* name */}}
{{- define "finsight.name" -}}
{{ .Chart.Name }}
{{- end }}