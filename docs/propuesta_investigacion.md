# Mini Proyecto de Investigación — Análisis de Redes Sociales

**Curso:** Redes Sociales y Análisis de Datos (RSAD)
**Dataset:** *Daily Social Media Active Users* (Kaggle, `umeradnaan/daily-social-media-active-users`)
**Fecha:** 2026-05-15

---

## 1. Research Title

**"Topología latente del uso global de redes sociales: construcción de una red multicapa de similitud conductual a partir del dataset *Daily Social Media Active Users*"**

---

## 2. Research Problem

El uso de redes sociales se ha consolidado como una práctica cotidiana de escala planetaria, distribuida de forma heterogénea entre plataformas (Meta, ByteDance, Google), categorías de uso (social networking, video sharing, messaging, entertainment) y contextos geográficos. Sin embargo, los datasets tabulares de actividad —como el que sustenta este estudio— rara vez incluyen vínculos explícitos entre usuarios, lo que ha llevado a buena parte de la investigación cuantitativa a analizar a los usuarios como observaciones independientes, ignorando estructuras relacionales potenciales. Esta omisión es problemática: el análisis de redes sociales (Social Network Analysis, SNA) ha demostrado de forma consistente que las regularidades conductuales —tiempo dedicado a la plataforma, propósito de uso, estatus de verificación, antigüedad de la cuenta— son fenómenos *relacionales* antes que estrictamente individuales (Wasserman & Faust, 1994; revisiones recientes en *ACM Computing Surveys*, 2024).

La **motivación** de esta investigación es metodológica y sustantiva. **Metodológicamente**, busca demostrar cómo un dataset puramente tabular y sin enlaces explícitos puede convertirse —mediante criterios de similitud rigurosos— en una *social network* analizable con instrumentos clásicos de SNA. **Sustantivamente**, persigue identificar estructuras latentes de comportamiento que agrupen a usuarios sintéticos según patrones compartidos de plataforma, país, propósito de uso y tiempo diario.

La **importancia práctica** es triple: (i) ofrece a plataformas, anunciantes y reguladores un mapa de *behavioral clusters* y *high-centrality nodes* en el ecosistema de medios sociales; (ii) provee una metodología replicable de transformación tabular→relacional aplicable a otros corpus sin enlaces; (iii) aporta evidencia visual e interpretable sobre la convergencia o divergencia conductual entre países y plataformas. La **relevancia para la investigación en comportamiento en medios sociales** es clara: la literatura sobre *cross-platform behavior* y *multiplexity* (Hristova et al., *EPJ Data Science*, 2016; ScienceDirect, 2024) muestra que los patrones agregados sólo emergen cuando se proyectan en estructuras de red.

Finalmente, el problema es **factible** dado el dataset disponible: 10 000 registros sintéticos son suficientes para construir grafos densos pero computacionalmente tratables; las variables disponibles permiten al menos cuatro criterios independientes de enlace; y la naturaleza sintética del corpus —aunque limita la validez ecológica— elimina los riesgos éticos de privacidad y habilita la exploración metodológica abierta.

---

## 3. Research Question

> **¿Qué estructuras comunitarias y nodos de alta centralidad emergen al transformar el dataset tabular *Daily Social Media Active Users* en una red multicapa de similitud conductual definida por plataforma, país, categoría de uso y tiempo diario, y en qué medida estas estructuras revelan patrones globales de engagement no observables directamente en los datos tabulares?**

La pregunta es **medible** (centralidad, modularidad, densidad), **realista** (todas las variables necesarias están en el dataset), **data-driven** (no presupone hipótesis sustantivas previas) y **orientada a métodos de red** (community detection, centrality analysis, multilayer network analysis).

---

## 4. Objectives

### Objetivo general

Diseñar, construir y analizar una representación de red multicapa derivada del dataset *Daily Social Media Active Users*, evaluando comunidades de usuarios y nodos de alta centralidad como manifestación estructural de patrones globales de engagement en redes sociales.

### Objetivos específicos

1. **Caracterizar** las propiedades estadísticas y distribucionales de cada variable del dataset, identificando los sesgos introducidos por la generación sintética.
2. **Derivar** variables de ingeniería de características (account age, engagement tier, behavioral profile) que sustenten criterios de enlace conductual.
3. **Construir** al menos tres redes alternativas: una *simple network* de similitud entre usuarios (k-NN graph), una *bipartite network* usuarios↔plataformas, y una *multilayer network* con capas por criterio de enlace.
4. **Calcular** métricas estructurales clave —degree centrality, betweenness centrality, closeness centrality, eigenvector centrality, clustering coefficient, network density, connected components— sobre cada red propuesta.
5. **Detectar** comunidades mediante algoritmos comparables (Louvain y Leiden) y validar la robustez de la partición con análisis de sensibilidad sobre umbrales de similitud.
6. **Interpretar** los hallazgos topológicos en términos de patrones plataforma-país-comportamiento, y proponer una estrategia de enriquecimiento textual vía *APIs* públicas para futuras extensiones.

---

## 5. Dataset Understanding

### Características y estructura
El dataset *Daily Social Media Active Users* contiene **10 000 filas** de actividad sintética. Cada fila representa un usuario único caracterizado por siete atributos: `Platform`, `Owner`, `Primary Usage`, `Country`, `Daily Time Spent (min)`, `Verified Account`, `Date Joined`. Cinco variables son categóricas, una es numérica continua (tiempo diario), una es booleana (verificación) y una es temporal (fecha de ingreso).

### Implicaciones de la naturaleza sintética
La generación sintética garantiza ausencia de identificadores personales, pero impone tres limitaciones epistemológicas: (i) las correlaciones entre variables reflejan los *parámetros del generador*, no necesariamente regularidades empíricas; (ii) la distribución de países y plataformas puede haberse muestreado uniformemente o con sesgos artificiales no documentados; (iii) toda inferencia causal queda inhabilitada. No obstante, el corpus es **válido como banco de pruebas metodológico**: el objetivo no es descubrir leyes sociales, sino demostrar y refinar un *pipeline* analítico replicable.

### Sesgos potenciales
- **Sesgo de muestreo geográfico**: posible sobre-representación de mercados anglófonos.
- **Sesgo de plataforma**: distribución potencialmente equilibrada que no refleja cuotas de mercado reales.
- **Sesgo conductual**: distribuciones de tiempo diario probablemente paramétricas (normal, log-normal), lo que produce comunidades de similitud artificialmente nítidas (cf. *Surveillance & Society* 2024 sobre limitaciones epistemológicas de datos sintéticos).
- **Sesgo temporal**: la fecha de ingreso puede haberse muestreado uniformemente, ocultando ciclos de adopción reales.

### Fortalezas para SNA
- **Volumen suficiente** (n=10 000) para grafos densos pero manejables.
- **Multidimensionalidad** (categoría, geografía, temporalidad, intensidad) que habilita redes multicapa naturales.
- **Privacidad inherente** por construcción.

### Limitaciones y restricciones
- Ausencia de variables textuales (compensable vía *external APIs*).
- Ausencia de enlaces de interacción (compensable vía similitud).
- Ausencia de variables psicodemográficas (edad, género), lo que limita el análisis de homofilia.

### Aporte de cada variable a la construcción de red

| Variable | Rol en construcción de red |
|---|---|
| `Platform` | Base para *bipartite network* user↔platform; capa en la *multilayer network*. |
| `Owner` | Atributo de proyección de plataformas (meta-comunidad corporativa). |
| `Primary Usage` | Define enlaces por homofilia funcional. |
| `Country` | Define enlaces geográficos; capa territorial en multilayer. |
| `Daily Time Spent` | Variable continua para similitud cuantitativa. |
| `Verified Account` | Atributo nodal binario para análisis de homofilia y centralidad condicionada. |
| `Date Joined` | Permite derivar *account age*; criterio de cohorte. |

---

## 6. Network Design

### 6.1 Red propuesta principal: Multilayer Network de Similitud Conductual

#### Network Type
**Multilayer Network**. Ningún criterio de enlace único captura la complejidad del fenómeno: dos usuarios pueden estar conectados por geografía pero diferir en intensidad de uso, o compartir plataforma y categoría sin compartir país. La estructura multicapa preserva la heterogeneidad relacional y permite aplicar la teoría de *multiplexity* (Kivelä et al., 2014).

#### Nodes
Cada nodo representa **un usuario único** del dataset (n=10 000). Atributos nodales: `Platform`, `Owner`, `Primary Usage`, `Country`, `Daily Time Spent`, `Verified Account`, `Account Age`.

#### Links (Edges)
Aristas no dirigidas, ponderadas, distribuidas en cuatro capas:
- **L1 — Capa de plataforma**: arista si dos usuarios comparten `Platform`.
- **L2 — Capa geográfica**: arista si comparten `Country`.
- **L3 — Capa de propósito**: arista si comparten `Primary Usage`.
- **L4 — Capa de intensidad**: arista si la distancia normalizada en `Daily Time Spent` es menor que un umbral τ.

Para evitar grafos completos en L1–L3, se aplica un **filtrado k-NN dentro de cada categoría compartida**, conectando a cada usuario sólo con sus *k* vecinos más próximos en el espacio de atributos continuos (Dong et al., 2011). Esto reduce la complejidad a O(n·k·log n).

#### Link Generation Criteria

Sea $u_i, u_j$ dos usuarios. Definimos:

- $w_{ij}^{(L1)} = \mathbb{1}[\text{Platform}_i = \text{Platform}_j]$
- $w_{ij}^{(L2)} = \mathbb{1}[\text{Country}_i = \text{Country}_j]$
- $w_{ij}^{(L3)} = \mathbb{1}[\text{PrimaryUsage}_i = \text{PrimaryUsage}_j]$
- $w_{ij}^{(L4)} = \mathbb{1}[|T_i - T_j| \leq \tau \cdot \sigma_T]$

donde $T_i$ es `Daily Time Spent` normalizado, $\sigma_T$ su desviación estándar y τ ∈ {0.10, 0.25, 0.50} se evalúa por sensibilidad. Una **arista agregada** se define como $w_{ij} = \sum_\ell \alpha_\ell w_{ij}^{(\ell)}$.

### 6.2 Diseños alternativos

#### Alternativa 1 — Simple Network: k-NN graph global
**Tipo**: Simple Network ponderada.
**Nodos**: 10 000 usuarios.
**Aristas**: cada usuario se conecta a sus *k* vecinos más cercanos según **distancia de Gower** sobre $(\text{Platform}, \text{Country}, \text{PrimaryUsage}, \text{Verified}, T_{\text{daily}}, \text{AccountAge})$.

**Ventajas**: simplicidad analítica; métricas clásicas directamente aplicables.
**Limitaciones**: colapsa la heterogeneidad relacional en un único peso; pérdida de interpretabilidad por capa.

#### Alternativa 2 — Bipartite Network: User ↔ Platform
**Tipo**: Bipartite Network.
**Nodos**: $V_1$ = usuarios; $V_2$ = plataformas únicas (~5–8).
**Aristas**: arista $(u_i, p_k)$ si el usuario $u_i$ usa la plataforma $p_k$, ponderada por `Daily Time Spent`.
**Proyecciones**: grafo one-mode sobre usuarios y sobre plataformas.

**Ventajas**: estructura natural usuario-afiliación; revela qué plataformas concentran tipos de usuarios.
**Limitaciones**: el grado de los nodos-plataforma será muy alto; la proyección puede producir grafos casi completos.

#### Alternativa 3 — Multilayer Network (propuesta principal, 6.1)
**Ventajas**: máxima fidelidad fenoménica; habilita métricas multicapa.
**Limitaciones**: mayor complejidad computacional y conceptual; requiere bibliotecas especializadas (py3plex, multinetx).

---

## 7. Methodology

### 7.1 Research Approach
**Cuantitativo, exploratorio**. La naturaleza del dataset (sintético, sin texto) y los objetivos (descubrimiento de estructura) hacen idóneo un abordaje cuantitativo no inferencial.

### 7.2 Research Design
**Exploratorio-descriptivo**. Exploratorio porque no se conocen *a priori* las comunidades latentes ni la distribución de centralidad. Descriptivo porque el objetivo es caracterizar topología y comunidades, no predecir.

### 7.3 Data Acquisition

```python
import kagglehub, pandas as pd, os
path = kagglehub.dataset_download("umeradnaan/daily-social-media-active-users")
csv_file = [f for f in os.listdir(path) if f.endswith(".csv")][0]
df = pd.read_csv(os.path.join(path, csv_file))
```

Se versiona el dataset con su hash SHA-256 para garantizar reproducibilidad.

### 7.4 Data Cleaning
- **Missing values**: imputación por moda (categóricas) y mediana (`Daily Time Spent`); descarte si `Date Joined` inválida.
- **Duplicates**: eliminación por hash completo de la fila.
- **Outliers**: identificación por IQR (k=3); se marca con flag `is_outlier`, no se elimina.
- **Categorical encoding**: ordinal para distancia de Gower; one-hot para visualización.
- **Date parsing**: `account_age_days = (2026-05-15 − Date_Joined).days`.

### 7.5 Feature Engineering

| Variable derivada | Definición | Utilidad para SNA |
|---|---|---|
| `account_age_days` | Diferencia hoy − Date Joined | Atributo nodal; cohorte temporal. |
| `engagement_tier` | Quintiles de `Daily Time Spent` | Coloring en visualización. |
| `behavioral_profile` | K-Means (k=5) sobre tiempo y antigüedad | Criterio de enlace conductual. |
| `country_cluster` | Agrupación de países por continente | Reduce cardinalidad de L2. |
| `is_meta_owner`, … | Flags por `Owner` | Análisis de coberturas corporativas. |

### 7.6 Network Construction Pipeline

1. Importar dataset (kagglehub → DataFrame).
2. Limpiar y preprocesar.
3. Generar features.
4. Calcular similitud (Gower / coincidencia categórica + distancia normalizada).
5. Construir adyacencia (k-NN con k ∈ {10, 15, 25}).
6. Construir grafo (`networkx.Graph` / `py3plex.MultilayerNetwork`).
7. Calcular métricas.
8. Detección de comunidades (Louvain, Leiden).
9. Visualizar (matplotlib, Gephi `.gexf`).
10. Persistir en Neo4j para consultas Cypher.

### 7.7 Validation
- **Robustness**: 100 ejecuciones de Leiden; varianza de modularidad.
- **Sensibilidad**: τ ∈ {0.10, 0.25, 0.50}; k ∈ {10, 15, 25}.
- **Calidad**: modularidad de Newman (≥0.3); clustering coefficient; assortativity por `Platform` y `Country`.
- **Validación cruzada**: NMI y ARI entre Louvain y Leiden.
- **Null model**: comparación contra Erdős–Rényi y modelos de configuración.

### 7.8 Ethical Considerations
- **Datos sintéticos**: eliminan riesgos de privacidad directos pero NO el problema de representatividad. La literatura advierte que los datos sintéticos pueden amplificar sesgos del generador. Toda inferencia se enunciará como "patrón en datos simulados".
- **Sesgos algorítmicos**: la elección de τ y *k* condiciona qué comunidades emergen; se documenta cada elección.
- **Interpretación responsable**: los hallazgos se enmarcan como *demostraciones metodológicas*, no como conclusiones sustantivas sobre comportamiento humano real.

---

## 8. Network Analysis Techniques

| Técnica | Qué mide | Pertinencia |
|---|---|---|
| **Degree Centrality** | Conexiones directas. | Usuarios "típicos" con perfiles compartidos comunes. |
| **Betweenness Centrality** | Caminos más cortos atravesados. | Usuarios-puente entre comunidades plataforma-país. |
| **Closeness Centrality** | Inversa de distancia promedio. | "Centralidad" de difusión potencial. |
| **Eigenvector Centrality** | Centralidad recursiva por vecinos. | Usuarios conectados a clusters densos (análogo a influencia). |
| **Community Detection** (Leiden, Louvain) | Particiones de máxima modularidad. | Núcleo de la pregunta: comunidades conductuales latentes. |
| **Network Density** | Aristas observadas / posibles. | Diagnóstico de saturación al variar τ y k. |
| **Clustering Coefficient** | Cierre triangular. | Indicador de comunidades de homofilia. |
| **Connected Components** | Subgrafos conexos. | ¿La red está fragmentada o tiene componente gigante? |
| **Influence Analysis** (PageRank, k-core) | Importancia estructural global. | Jerarquiza usuarios influyentes. |

---

## 9. Text Mining Component

El dataset carece de texto. Se propone enriquecerlo mediante:

| Fuente | Estrategia de integración | Técnicas NLP |
|---|---|---|
| **Twitter/X API** | Recolectar últimas 100 publicaciones públicas con `lang` por `Country` y *hashtag* por `Platform`. Merge en (Country, Platform). | TF-IDF, LDA, sentimiento (VADER, transformers). |
| **Reddit API** (PRAW) | Posts/comentarios en subreddits por plataforma. | Topic modeling, keyword extraction (KeyBERT). |
| **YouTube Data API v3** | Para `Primary Usage = video sharing`: tendencias por `regionCode`. | Categorización temática. |
| **Google Trends** (pytrends) | Interés relativo por plataforma y país. | Correlación temporal con `Date Joined`. |
| **News APIs** (NewsAPI, GDELT) | Cobertura mediática. | NER, sentiment scoring. |

**Integración**: los rasgos derivados (sentimiento, *topic vector*, volumen) se asignan como **atributos nodales** a nodos-país o nodos-plataforma. En la multicapa, definen una **quinta capa textual** $L_5$.

---

## 10. Tools and Technologies

- **Python 3.11+** — orquestación del pipeline.
- **NetworkX** — construcción de grafos simples/bipartitos; centralidades; componentes.
- **py3plex / multinetx** — análisis multicapa.
- **Gephi** — visualización interactiva (ForceAtlas2, Yifan Hu).
- **Neo4j** — almacenamiento orientado a grafos; consultas Cypher.
- **Pandas** — manipulación tabular.
- **Scikit-learn** — distancia de Gower, K-Means, normalizaciones.
- **NLTK / spaCy** — NLP del corpus enriquecido.
- **python-louvain / leidenalg / igraph** — detección de comunidades.
- **R (igraph, statnet)** — validación estadística cruzada (ARI, NMI vía mclust).

---

## 11. Expected Results

1. **Comunidades**: 8–15 dominantes alineadas con tuplas (`Platform` × `Primary Usage`); comunidades secundarias geográficas.
2. **Nodos de alta centralidad**: perfiles multiplataforma dominarán *betweenness* y *eigenvector*.
3. **Patrones geográficos**: clusters fuertes en regiones con plataformas dominantes (ByteDance en Asia; Meta en occidente).
4. **Engagement por plataforma**: en la proyección bipartita, plataformas como TikTok tendrán *clustering coefficient* alto en tier "High".
5. **Jerarquías de influencia**: ~5 % de nodos concentrarán acceso a regiones densas; intersección parcial con `Verified Account = True`.
6. **Hallazgo no obvio**: "puentes invisibles" — usuarios de baja `Daily Time Spent` pero alto `account_age_days` que conectan comunidades de alta intensidad.

---

## 12. Feasibility Analysis

- **Data availability**: ✅ Acceso público vía `kagglehub`; ~5 MB.
- **Complexity**: media. Cuello de botella en k-NN (O(n·k·log n) con NN-Descent). Una laptop con 16 GB RAM lo procesa en minutos.
- **Implementation effort**: 60–80 horas: limpieza (10h), grafos (20h), métricas y comunidades (15h), validación (15h), visualización (10h), enriquecimiento textual opcional (10h).
- **Technical limitations**: naturaleza sintética invalida conclusiones sustantivas; criterios de enlace son construcciones del investigador; sensibilidad a la métrica de distancia mixta.
- **Time requirements**: factible en 14–16 semanas con 5–6 h semanales.
- **Difficulty score: 6/10**. No es trivial (1–3 sería análisis tabular básico) ni avanzado (8–10 implicaría redes temporales, inferencia causal o GNNs).

**Evaluación global: ALTA factibilidad**. Ejecutable con recursos estándar; alcance adecuado al horizonte del curso; alto valor pedagógico al integrar *feature engineering*, construcción de grafos desde datos no relacionales, métricas de SNA, detección de comunidades y enriquecimiento externo vía APIs.

---

## Referencias

- Traag, V., Waltman, L., & van Eck, N. J. (2019). From Louvain to Leiden: guaranteeing well-connected communities. *Scientific Reports*. https://www.nature.com/articles/s41598-019-41695-z
- Hristova, D., Noulas, A., Brown, C., Musolesi, M., & Mascolo, C. (2016). A multilayer approach to multiplexity and link prediction in online geo-social networks. *EPJ Data Science*. https://link.springer.com/article/10.1140/epjds/s13688-016-0087-z
- Kumar, A. et al. (2024). Social Network Analysis: A Survey on Process, Tools, and Application. *ACM Computing Surveys*. https://dl.acm.org/doi/10.1145/3648470
- Dong, W., Charikar, M., & Li, K. (2011). Efficient K-Nearest Neighbor Graph Construction for Generic Similarity Measures. *WWW '11*. https://www.cs.princeton.edu/cass/papers/www11.pdf
- Wasserman, S., & Faust, K. (1994). *Social Network Analysis: Methods and Applications*. Cambridge University Press.
- Kivelä, M., et al. (2014). Multilayer networks. *Journal of Complex Networks*, 2(3), 203–271.
- UK Statistics Authority. *Ethical considerations relating to the creation and use of synthetic data*. https://uksa.statisticsauthority.gov.uk/publication/ethical-considerations-relating-to-the-creation-and-use-of-synthetic-data/pages/5/
- Olteanu, A., Castillo, C., Diaz, F., & Kıcıman, E. (2019). Social Data: Biases, Methodological Pitfalls, and Ethical Boundaries. *Frontiers in Big Data*. https://www.frontiersin.org/journals/big-data/articles/10.3389/fdata.2019.00013/full
