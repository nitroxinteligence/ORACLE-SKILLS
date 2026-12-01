"""Convert source records into attributable Obsidian notes; load authored Q&A separately."""
import collections
import json
from pathlib import Path
import re
import shutil
import sqlite3
import unicodedata
from .common import DATE,PREFIX,VAULT,clock,markdown_body,note,read_json,sha256,slug,wiki,write_json
from .source_rules import clean_segments

TOPICS={
 'marketing-ideologico':['Marketing ideológico','ideolog','visao de mundo'],
 'criacao-de-movimento':['Criação de movimento','movimento','revolucao'],
 'grande-ideal':['Grande ideal','grande ideal','causa'],
 'lideranca':['Liderança','lider','lideranca'],
 'jornada-do-heroi':['Jornada do herói','jornada','heroi','individuacao'],
 'inimigo-em-comum':['Inimigo em comum','inimigo','oposicao','descrente'],
 'comunidade-engajada':['Comunidade engajada','comunidade','tribo','engajamento'],
 'mito-rito-doutrina':['Mito, rito e doutrina','mito','rito','doutrina'],
 'identidade-e-pertencimento':['Identidade e pertencimento','identidade','pertencimento'],
 'doutrina-e-crencas':['Doutrina e crenças','crenca','doutrina'],
 'historia-de-origem':['História de origem','origem','historia de criacao'],
 'simbolos-e-linguagem':['Símbolos e linguagem','simbolo','linguagem','vocabulario'],
 'posicionamento':['Posicionamento','posicionamento','posicionar'],
 'autoralidade-e-autenticidade':['Autoralidade e autenticidade','autoral','autentic'],
 'repertorio-e-criatividade':['Repertório e criatividade','repertorio','criatividade'],
 'arquetipos-e-personagem':['Arquétipos e personagem','arquetipo','personagem'],
 'narrativa-e-storytelling':['Narrativa e storytelling','narrativa','storytelling'],
 'atencao-e-viralizacao':['Atenção e viralização','atencao','viral','polemica'],
 'conteudo-de-captacao-e-conversao':['Conteúdo de captação e conversão','captacao','conversao'],
 'funil-cnp':['Funil CNP','cnp','crenca narrativa promessa'],
 'funis-de-doutrinacao':['Funis de doutrinação','funil','funis','doutrinacao'],
 'planejamento-editorial':['Planejamento editorial','editorial','campanha','planejamento','conteudo infinito'],
 'comunicacao-e-retorica':['Comunicação e retórica','comunicacao','retorica','oratoria'],
 'marca-e-diferenciacao':['Marca e diferenciação','marca','diferencia','singular'],
 'ecossistema-de-produtos':['Ecossistema de produtos','ecossistema','escada de valor','produtos'],
 'ofertas-e-monetizacao':['Ofertas e monetização','oferta','monetiza','ticket'],
 'vendas-e-confianca':['Vendas e confiança','venda','confianca'],
 'retencao-e-ltv':['Retenção e LTV','retencao','ltv','recompra'],
 'clientes-e-publico':['Clientes e público','cliente','publico','persona','nicho'],
 'bolhas-e-algoritmos':['Bolhas e algoritmos','bolha','algoritmo'],
 'ia-e-soberania-cognitiva':['IA e soberania cognitiva','inteligencia artificial','soberania','automacao'],
 'cultura-brasileira-e-identidade':['Cultura brasileira e identidade','brasil','brasileiro','cultura'],
 'evolucao-e-contradicoes-do-metodo':['Evolução e contradições do método','contradicao','autenticidade','principios'],
 'estudos-de-caso':['Estudos de caso','duolingo','apple','nike','farm','caso'],
 'construcao-de-clone-digital':['Construção de clone digital','clone','digital twin'],
 'memoria-rag-e-avaliacao':['Memória, RAG e avaliação','memoria','rag','avaliacao']
}


def plain(text):
    return ''.join(x for x in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(x))


def related_topics(text):
    normalized=plain(text)
    scores=[]
    for key,values in TOPICS.items():
        score=sum(len(re.findall(r'\b'+re.escape(term),normalized)) for term in values[1:])
        if score: scores.append((score,key))
    return [key for score,key in sorted(scores,reverse=True)]


def run_sources(workspace,root):
    workspace=Path(workspace)
    root=Path(root)
    connection=sqlite3.connect('file:'+str(workspace/'work/davi/corpus.sqlite')+'?mode=ro',uri=True)
    records=[]
    coverage=[]
    names=set()
    for source_id,payload in connection.execute('SELECT id,metadata FROM sources ORDER BY id'):
        source=json.loads(payload)
        name=slug(source_id)
        if name in names: raise RuntimeError('Source filename collision: '+name)
        names.add(name)
        original=Path(source['backing_file']) if source.get('backing_file') else None
        transcript=read_json(original,{}) if original else {}
        raw_relative=Path('brutos/davi')/original.relative_to(workspace/'work/davi') if original else None
        if raw_relative and not (root/raw_relative).exists(): raise RuntimeError('Missing captured file '+str(raw_relative))
        duration=source.get('duration_seconds')
        segments,changes=clean_segments(transcript.get('segments',[]),duration,source['extraction_method'].startswith('local_mlx'))
        original_status=source['search_status']
        status=original_status
        if status=='quarantined' or not transcript.get('text','').strip(): segments=[]
        if not segments and status!='quarantined': status='no_text'
        source['original_search_status']=original_status
        source['search_status']=status
        text=' '.join(x['text'] for x in segments)
        topics=related_topics(text)
        local_relative=Path('tratados/transcricoes')/(name+'.md')
        raw_links=[wiki(raw_relative,'Captura bruta')] if raw_relative else []
        intro=f"Fonte: [{source['title']}]({source['url']}). Publicação: {source.get('date') or 'data não disponível'}. Método: {source['extraction_method']}. Estado de busca: {status}.\n\n"
        intro+='Autoria: material sem diarização; conferir a voz e o contexto antes de atribuir uma passagem a Davi. Revisão humana integral do áudio: não realizada.\n\n'
        if raw_links: intro+=' · '.join(raw_links)+'\n\n'
        if source.get('quality_flags'): intro+='Ressalvas automáticas/editoriais: '+', '.join(source['quality_flags'])+'.\n\n'
        if source.get('editorial_notes'): intro+='Notas de revisão textual: `'+json.dumps(source['editorial_notes'],ensure_ascii=False).replace('`','\\`')+'`.\n\n'
        if topics: intro+='Navegação temática automática, a conferir no contexto: '+', '.join(wiki('Q&A/'+key,TOPICS[key][0]) for key in topics[:6])+'.\n\n'
        if not segments:
            body=intro+'## Estado do conteúdo\n\nNão há fala tratada utilizável para consulta nesta fonte. A captura bruta e o diagnóstico são preservados, sem completar o conteúdo a partir de título ou caption.\n'
        else:
            lines=['- **'+clock(x['start'])+'** '+x['text'] for x in segments]
            body=intro+'## Transcrição tratada\n\n<!-- TRANSCRIPT-BEGIN -->\n'+'\n'.join(lines)+'\n<!-- TRANSCRIPT-END -->\n'
        path=note(root,local_relative,source['title'],body,'source',raw_links,{'source_id':source_id,'source_kind':'transcript','source_url':source['url'],'source_path':str(raw_relative) if raw_relative else None,'source_date':source.get('date'),'capture_method':source['extraction_method'],'search_status':status,'duration_seconds':duration,'quality_flags':source.get('quality_flags',[]),'normalization_changes':changes,'human_audio_review':False,'speaker_identification':'not_diarized'})
        updated={**source,'backing_file':str(raw_relative) if raw_relative else None,'note_path':str(local_relative),'note_sha256':sha256(path),'topics_automatic':topics,'normalization_changes':changes}
        records.append(updated)
        coverage.append({'source_id':source_id,'search_status':status,'topics_automatic':topics,'qa_manual_coverage':'verify_in_qa_citations'})
        if len(records)%50==0: print(json.dumps({'phase':'transform_sources','notes':len(records)}),flush=True)
    connection.close()
    write_json(root/'referencias/catalogo-fontes.json',records)
    write_json(root/'etl/cobertura-tematica.json',coverage)
    write_json(root/'etl/temas.json',{k:v[0] for k,v in TOPICS.items()})
    for name in ['reels.json','youtube.json']:
        target=root/'tratados/fichas'/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(workspace/'outputs/agente-davi-ribas/metodo'/name,target)
    for filename in ['fundamentos.md','podcasts-e-evolucao.md','lives-recentes.md','mapa-do-conhecimento.md']:
        body=markdown_body((workspace/'outputs/agente-davi-ribas/metodo'/filename).read_text())
        note(root,'tratados/sinteses/'+filename,body.splitlines()[0].lstrip('# '),'\n'.join(body.splitlines()[1:]),'concept',[wiki('referencias/indice'),wiki('Q&A/indice')])
    reports={'reddit-analysis.md':'reddit.md','youtube-analysis.md':'youtube-clones.md','x-technical-analysis.md':'x-e-arquitetura.md'}
    for origin,destination in reports.items():
        original=workspace/'work/research/notes'/origin
        text=original.read_text()
        description='Registro da pesquisa de construção de agentes. As opiniões destes autores não são ensinamentos de Davi Ribas. Os caminhos de trabalho citados no histórico foram preservados na captura original; os snapshots estão em brutos/pesquisa/.\n\n'
        note(root,'pesquisa/'+destination,text.splitlines()[0].lstrip('# '),description+'\n'.join(text.splitlines()[1:]),'concept',[wiki('brutos/pesquisa/notes/'+origin),wiki('referencias/indice')])
    editorial=read_json(workspace/'outputs/agente-davi-ribas/fontes/livros-e-revistas.json',[])
    for item in editorial:
        relative='referencias/'+('revistas/' if item['id'].startswith('eter:') else 'livros/')+item['id'].replace(':','-')+'.md'
        body=f"Registro editorial: [{item['title']}]({item['url']}).\n\nEstado: {item['status']}. A íntegra não foi adquirida nem lida; este registro não fornece conhecimento do corpo da obra.\n\n"
        if item['id']=='book:encontre-sua-marca-3': body+='Davi consta entre os autores de uma obra coletiva. A autoria do livro inteiro não lhe é atribuída.\n\n'
        body+='Metadados: '+json.dumps({k:v for k,v in item.items() if k not in ['url','status']},ensure_ascii=False)+'.\n\n'+wiki('referencias/indice')+' · '+wiki('Q&A/indice')
        note(root,relative,item['title'],body,'source',[wiki('brutos/entrega-original/fontes/livros-e-revistas.json')],{'source_url':item['url'],'source_kind':'web','full_text_included':False})
    write_json(root/'referencias/bibliografia.json',editorial)
    podcasts=[r for r in records if r['kind']=='podcast']
    note(root,'referencias/podcasts/indice.md','Podcasts e participações','\n'.join('- '+wiki(r['note_path'],r['title'])+' | '+r.get('date','') for r in podcasts)+'\n\n'+wiki('referencias/indice'),'index')
    print(json.dumps({'phase':'transform_sources','complete':True,'source_notes':len(records),'podcasts':len(podcasts),'editorial_items':len(editorial)}),flush=True)
    return records


def load_qa(root,qa_directories):
    root=Path(root)
    copied=[]
    manifests=[]
    for directory in map(Path,qa_directories):
        paths=sorted(p for p in directory.glob('*.md') if p.stem in TOPICS)
        if len(paths)!=12: raise RuntimeError(f'Expected 12 authored Q&A notes in {directory}; found {len(paths)}')
        for source in paths:
            text=source.read_text()
            if chr(0x2014) in text: raise RuntimeError('Forbidden punctuation in '+str(source))
            target=root/'Q&A'/source.name
            target.parent.mkdir(exist_ok=True)
            target.write_text(text,encoding='utf-8')
            copied.append(target)
        manifest=directory/'manifesto.json'
        if manifest.exists():
            target=root/'etl'/(directory.name+'-leitura.json')
            shutil.copy2(manifest,target)
            manifests.append(str(target.relative_to(root)))
    if {p.stem for p in copied}!=set(TOPICS): raise RuntimeError('Thematic Q&A coverage mismatch')
    questions=sum(len(re.findall(r'^##\s+.*\?',p.read_text(),re.M)) for p in copied)
    words=sum(len(markdown_body(p.read_text()).split()) for p in copied)
    write_json(root/'etl/tratamento-qa.json',{'notes':len(copied),'questions_detected':questions,'body_words':words,'reading_manifests':manifests,'scope':'human_audio_review_not_performed; synthesis_from_agent_text_reading','files':[{'path':str(p.relative_to(root)),'sha256':sha256(p)} for p in copied]})
    return {'notes':len(copied),'questions':questions,'words':words}


def write_indexes(root):
    root=Path(root)
    records=read_json(root/'referencias/catalogo-fontes.json',[])
    editorial=read_json(root/'referencias/bibliografia.json',[])
    qa=read_json(root/'etl/tratamento-qa.json',{})
    qa_links='\n'.join('- '+wiki('Q&A/'+key,values[0]) for key,values in TOPICS.items())
    note(root,'Q&A/indice.md','Q&A do especialista Davi Ribas',f"Tratamento temático: {qa.get('notes',0)} notas, {qa.get('questions_detected',0)} perguntas detectadas e {qa.get('body_words',0)} palavras no corpo. As respostas separam ensino documentado, síntese e aplicação. As duas notas sobre clones e RAG tratam de pesquisa externa.\n\n"+qa_links+'\n\n'+wiki('Q&A/por-fonte/indice','Anexo: perguntas e respostas por fonte')+'\n\n'+wiki('referencias/indice')+' · '+wiki('etl/relatorio'),'index')
    for platform in ['instagram','youtube']:
        selected=[r for r in records if r.get('platform')==platform or r['id'].startswith('ig:' if platform=='instagram' else 'yt:')]
        source_links='\n'.join('- '+wiki(r['note_path'],r['title'])+' | '+r['id']+' | '+r['search_status'] for r in selected)
        note(root,'referencias/'+platform+'.md',platform.title()+': fontes audiovisuais',f'{len(selected)} publicações. Os estados de busca distinguem texto utilizável, quarentena e captura vazia.\n\n'+source_links+'\n\n'+wiki('referencias/indice')+' · '+wiki('Q&A/indice'),'index')
    source_links=wiki('referencias/instagram','Instagram: 126 publicações')+' · '+wiki('referencias/youtube','YouTube: 164 publicações')
    books='\n'.join('- '+wiki('referencias/'+('revistas/' if x['id'].startswith('eter:') else 'livros/')+x['id'].replace(':','-'),x['title']) for x in editorial)
    note(root,'referencias/indice.md','Referências e catálogo',f"{len(records)} publicações audiovisuais catalogadas, {len(editorial)} registros editoriais. As fontes podem repetir conteúdo entre plataformas.\n\n## Livro e revistas: metadados, sem íntegra\n\n"+books+'\n\n## Podcasts\n\n'+wiki('referencias/podcasts/indice')+'\n\n## Fontes audiovisuais\n\n'+source_links,'index',[wiki('Q&A/indice'),wiki('etl/relatorio')])
    note(root,'brutos/indice.md','Acervo bruto preservado','As capturas originais estão organizadas em davi/, pesquisa/ e entrega-original/. Os arquivos importados conservam seus identificadores originais, inclusive maiúsculas e sublinhados. Os nomes de notas derivadas seguem kebab-case.\n\nO manifesto de extração registra hash antes/depois, cópias exatas e remoção de campos de transporte/credenciais. Pesos do modelo ASR, arquivos temporários e downloads parciais não são conteúdo do acervo e não foram migrados. Fontes com erro continuam preservadas, mas não entram como ensino recuperável.\n\n'+wiki('etl/relatorio')+' · '+wiki('referencias/indice'),'index')
    note(root,'indice.md','Davi Ribas: especialista digital de conteúdo','Base canônica no Obsidian para a skill davi-ribas do Codex. Conhecimento público coletado, com Q&A, fontes e proveniência.\n\n## Consultar\n\n'+wiki('Q&A/indice','Perguntas e respostas por tema')+' · '+wiki('referencias/indice','Catálogo e referências')+' · '+wiki('referencias/podcasts/indice','Podcasts')+'\n\n## Acervo e processo\n\n'+wiki('brutos/indice')+' · '+wiki('etl/relatorio','Processo ETL e cobertura')+' · '+wiki('pesquisa/reddit','Reddit')+' · '+wiki('pesquisa/x-e-arquitetura','X e arquitetura')+' · '+wiki('pesquisa/youtube-clones','YouTube sobre clones')+'\n\n## Operação\n\nA skill é instalada no Codex com o comando $davi-ribas e consulta esta pasta em cada uso. A busca privilegia Q&A e volta às transcrições para conferir contexto e atribuição. A instalação local não ajusta os pesos do modelo nem prova equivalência cognitiva com o autor.\n\nLivros e revistas completos, conteúdo fechado, elementos visuais não transcritos e revisão humana dos áudios são lacunas registradas.','index',[wiki('Q&A/indice'),wiki('referencias/indice')])
