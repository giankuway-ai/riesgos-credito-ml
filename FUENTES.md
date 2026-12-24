# Fuentes

Las 20 clases parten del material de un curso (diapositivas, cuadernos y hojas de cálculo), que no se publica aquí. Esta lista reúne los libros, normas y guías que ese material cita, los textos oficiales que se consultaron después para contrastarlo y, en Proyecto, lecturas añadidas. Se enlaza cada fuente en su sitio de origen; no se copian los documentos. Enlaces revisados el 23 de diciembre de 2026.

## Provisiones

- **Bellini, T. (2019).** *IFRS 9 and CECL Credit Risk Modelling and Validation: A Practical Guide with Examples Worked in R and SAS*. Academic Press. ISBN 978-0-12-814940-9. [Página de la editorial](https://shop.elsevier.com/books/ifrs-9-and-cecl-credit-risk-modelling-and-validation/bellini/978-0-12-814940-9) (de pago). Es el libro base del módulo: staging, PD, LGD, EAD y ECL.
- **IASB. NIIF 9 *Instrumentos Financieros*.** Secciones 5.5 y B5.5 (deterioro) y párrafo 7.2.20 (transición). [Texto en español publicado por el MEF del Perú](https://mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_9_BV2024_IRACH.pdf) (PDF) · [Versión de la Fundación IFRS](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/spanish/2025/issued/ifrs9.html).
- **SBS del Perú. Resolución 11356-2008.** *Reglamento para la Evaluación y Clasificación del Deudor y la Exigencia de Provisiones*. [Texto con modificatorias](https://intranet2.sbs.gob.pe/dv_int_cn/1097/v12.0/Adjuntos/11356-2008.r.pdf) (PDF de junio de 2025). En abril de 2026 la SBS puso en consulta un reglamento que lo reemplazaría: [Resolución 01250-2026](https://busquedas.elperuano.pe/dispositivo/NL/2509920-1). Antes de usar la norma, comprueba cuál está vigente.
- **Comité de Basilea. Basel Framework, CRE31.** Fórmula de capital del enfoque IRB, que se usa para separar la pérdida esperada de la no esperada. [Capítulo CRE31](https://www.bis.org/committees/bcbs/basel-framework/81395/chapter.pdf) (PDF, en inglés).
- **EBA (2016). EBA/GL/2016/07.** Guías sobre la definición de default; de ahí sale el año de prueba para los reestructurados. [Página de la EBA](https://www.eba.europa.eu/activities/single-rulebook/regulatory-activities/credit-risk/guidelines-application-definition-default) (en inglés).

## Pricing

- **Phillips, R. (2013).** *Optimizing Prices for Consumer Credit*. Columbia University, CPRM Working Paper 2013-1. [Texto completo](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CPRM/2013-1_Price_Opt_for_Cons_Credit.pdf) (PDF, en inglés). Disposición a pagar y optimización de tasas.
- **Comité de Basilea. Basel Framework, CRE.** CRE30.24 y CRE31.15 (consumo revolvente), CRE31.16 (otro minorista) y CRE32.6 (LGD del enfoque básico). [Norma completa](https://www.bis.org/committees/bcbs/basel-framework/CRE/standard.pdf) (PDF, en inglés).
- **Comité de Basilea (2008).** *Principles for Sound Liquidity Risk Management and Supervision*, principio 4: incorporar el costo de liquidez en los precios internos. [Página del BIS](https://www.bis.org/publications/200809-guidelines-principles-sound-liquidity-risk-management-and-supervision) (en inglés). El curso solo dice «Principle 4»; se identificó este documento por el tema.
- **OCC (2016). Bulletin 2016-7.** *Funds Transfer Pricing: Interagency Guidance*. [Página de la OCC](https://www.occ.gov/news-issuances/bulletins/2016/bulletin-2016-7.html) (en inglés). El curso solo dice «OCC (2016)»; se identificó este boletín por el tema.
- **BCRP.** Tasa de referencia de la política monetaria. [Serie mensual](https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/resultados/PD04722MM/html).
- **Reserva Federal (2026). SR 26-2.** *Revised Guidance on Model Risk Management*; reemplaza a la SR 11-7. [Carta](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm) (en inglés).
- **Minitab.** Potencia y tamaño de muestra para dos proporciones. [Métodos y fórmulas](https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-2-proportions/methods-and-formulas/methods-and-formulas/) (en inglés).
- **scikit-learn.** [Calibración de probabilidades](https://scikit-learn.org/stable/modules/calibration.html) · [Errores comunes al separar muestras](https://scikit-learn.org/stable/common_pitfalls.html) (en inglés).
- **Sawtooth Software.** [Introducción al análisis conjoint](https://sawtoothsoftware.com/help/lighthouse-studio/manual/introduction-to-cva.html) (en inglés).

## Proyecto

- **Nota.** Los cuadernos de este módulo no citan bibliografía. Estas lecturas se añadieron después, para quien quiera ir al origen de cada método; las clases no se contrastaron línea por línea con ellas. Todas son de acceso libre y están en inglés.
- **WOE, IV y tramos.** Navas-Palencia, G. (2020). *Optimal binning: mathematical programming formulation*. [arXiv 2001.08025](https://arxiv.org/abs/2001.08025).
- **Regresión isotónica.** [Documentación de scikit-learn](https://scikit-learn.org/stable/modules/isotonic.html).
- **LightGBM.** Ke, G. y otros (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS. [Texto completo](https://proceedings.neurips.cc/paper_files/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf) (PDF).
- **Búsqueda de hiperparámetros (TPE).** Bergstra, J. y otros (2011). *Algorithms for Hyper-Parameter Optimization*. NeurIPS. [Texto completo](https://proceedings.neurips.cc/paper_files/paper/2011/file/86e8f7ab32cfd12577bc2619bc635690-Paper.pdf) (PDF).
- **Optuna.** Akiba, T. y otros (2019). *Optuna: A Next-generation Hyperparameter Optimization Framework*. [arXiv 1907.10902](https://arxiv.org/abs/1907.10902).
- **SHAP.** Lundberg, S. y Lee, S. (2017). *A Unified Approach to Interpreting Model Predictions*. [arXiv 1705.07874](https://arxiv.org/abs/1705.07874). Para árboles: Lundberg, S., Erion, G. y Lee, S. (2018). *Consistent Individualized Feature Attribution for Tree Ensembles*. [arXiv 1802.03888](https://arxiv.org/abs/1802.03888).
- **LIME.** Ribeiro, M., Singh, S. y Guestrin, C. (2016). *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*. [arXiv 1602.04938](https://arxiv.org/abs/1602.04938).
- **Calibración.** Niculescu-Mizil, A. y Caruana, R. (2005). *Predicting Good Probabilities With Supervised Learning*. ICML. [Texto completo](https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf) (PDF) · [Guía de scikit-learn](https://scikit-learn.org/stable/modules/calibration.html).
