---
title: {{title | dump}}
authors: {{authors | default("") | dump}}
citekey: {{citekey | dump}}
imported: '{{importDate | format("YYYY-MM-DD HH:mm")}}'
created: {% if _retained and _retained.created %}{{_retained.created | trim}}{% else %}{{importDate | format("YYYY-MM-DD")}}{% endif %}
updated: {{importDate | format("YYYY-MM-DD")}}
tags:
  - t/paper
---

<!-- {% persist "created" %}{% if not _retained or not _retained.created %}{{importDate | format("YYYY-MM-DD")}}{% endif %}{% endpersist %} -->

# {{title}}

{{bibliography}}

{% if desktopURI %}[Zotero]({{desktopURI}}){% endif %}
{% if abstractNote %}
## Abstract

{{abstractNote}}
{% endif %}

{% persist "overview" %}
{% if not _retained or not _retained.overview %}
# Quick View

## The Problem

## Inputs & Outputs

## Key Ideas & Key Insights

## Main Result & Conditions
{% endif %}
{% endpersist %}

# Reading Notes

{% persist "notes" %}

{% endpersist %}

# Annotations

{% persist "annotations" %}
{% set newAnnotations = (annotations or []) | filterby("date", "dateafter", lastImportDate) %}
{% if newAnnotations.length > 0 %}
### Imported: {{importDate | format("YYYY-MM-DD HH:mm")}}
{% for a in newAnnotations %}
{% if a.color == "#ffd400" %}<font color="#ffd400">background</font>{% elif a.color == "#ff6666" %}<font color="#ff6666">target</font>{% elif a.color == "#5fb236" %}<font color="#5fb236">methods</font>{% elif a.color == "#2ea8e5" %}<font color="#2ea8e5">results</font>{% else %}other{% endif %}{% if a.pageLabel %} · p. {{a.pageLabel}}{% endif %}
{% if a.annotatedText %}> {{a.annotatedText | replace("\n", "\n> ")}}{% endif %}
{% if a.imageRelativePath %}![[{{a.imageRelativePath}}]]{% endif %}
{% if a.comment %}{{a.comment}}{% endif %}
{% endfor %}
{% endif %}
{% endpersist %}

{% persist "review" %}
{% if not _retained or not _retained.review %}
# Summary

## Key Mechanisms

## Implementation

## Key Results

## Key Conclusions

# Strengths

# Weaknesses

# Can I do better?

# Takeaways

# Other comments
{% endif %}
{% endpersist %}
