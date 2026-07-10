# Contribuir

¡Gracias por ayudar a mantener actualizado este catálogo de recursos gratuitos de LLMs!

## Reglas importantes

1. **Solo servicios legítimos.** No se aceptan reverse-engineering de chatbots, scrapers ni APIs no oficiales.
2. **Verifica antes de proponer.** Confirma límites, modelos y URLs en la documentación oficial.
3. **Sé preciso con los límites.** Indica RPM/RPD/TPM/TPD y si se requiere tarjeta.
4. **No abuses de los free tiers** ni documentes trucos para evadir rate limits.
5. **Idioma:** español preferido en el README principal; PRs en inglés también son bienvenidos.

## Cómo contribuir

```bash
# 1. Fork + clone
git clone https://github.com/TU_USUARIO/ultimate-free-llm-resources.git
cd ultimate-free-llm-resources

# 2. Branch
git checkout -b feat/nuevo-proveedor

# 3. Edita README.md (y scripts/ si aplica)

# 4. Commit y PR
git add .
git commit -m "docs: add Provider X free tier"
git push origin feat/nuevo-proveedor
```

## Plantilla para un proveedor nuevo

```markdown
<details>
<summary><strong>📌 Nombre</strong> <a href="https://...">sitio</a></summary>

**Tipo:** Forever-free | Trial credits | Freemium
**Tarjeta:** No / Sí
**Límites:** X RPM · Y RPD · Z TPM
**Modelos:** lista actualizada
**Notas:** privacidad, training de datos, región

**Ejemplo:**
\`\`\`python
# snippet mínimo OpenAI-compatible si aplica
\`\`\`
</details>
```

## Checklist del PR

- [ ] Enlaces funcionan
- [ ] Límites y modelos verificados (fecha en el PR)
- [ ] No hay secretos ni API keys
- [ ] Formato consistente con el resto del README
- [ ] Actualizaste la tabla de comparación si aplica

## Reportar cambios

Si un free tier murió o cambió, abre un issue con:

- Proveedor + URL
- Qué cambió
- Fuente (docs / dashboard)
- Fecha de verificación
