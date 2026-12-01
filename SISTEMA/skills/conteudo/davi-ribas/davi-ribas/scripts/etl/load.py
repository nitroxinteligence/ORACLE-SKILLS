"""Load the prepared library and register only the requested local skill."""
import datetime as dt
from pathlib import Path
import shutil
import os
import re
from concurrent.futures import ThreadPoolExecutor,as_completed
from zoneinfo import ZoneInfo
from .common import PREFIX,VAULT,read_json,wiki,write_json


def run(staging,destination,skill_directory):
    staging=Path(staging).resolve()
    destination=Path(destination)
    validation=read_json(staging/'etl/validacao.json',{})
    if validation.get('status')!='passed': raise RuntimeError('A passing ETL validation is required before loading')
    if destination.exists(): raise RuntimeError('Destination already exists; refusing to overwrite a vault library')
    skill_directory=Path(skill_directory)
    if skill_directory.exists() or skill_directory.is_symlink(): raise RuntimeError('Skill name already exists; inspect before replacing')
    destination.mkdir(parents=True)
    copies=[]
    for directory,folders,files in os.walk(staging):
        folders[:]=[folder for folder in folders if folder not in {'__pycache__','indices'}]
        relative=Path(directory).relative_to(staging)
        target=destination/relative
        target.mkdir(parents=True,exist_ok=True)
        for filename in files:
            if not filename.endswith('.pyc'): copies.append((Path(directory)/filename,target/filename))
    with ThreadPoolExecutor(max_workers=8) as pool:
        for future in as_completed([pool.submit(shutil.copy2,source,target) for source,target in copies]): future.result()
    skill_directory.parent.mkdir(parents=True,exist_ok=True)
    skill_directory.symlink_to(destination,target_is_directory=True)
    index=VAULT/'SISTEMA/skills/conteudo/indice.md'
    text=index.read_text()
    entry=wiki('indice','Davi Ribas: especialista digital')
    if PREFIX+'/indice' not in text:
        text+='\n'+entry+' reúne o acervo coletado, transcrições e notas densas de Q&A. A skill davi-ribas do Codex consulta esta base canônica. '+wiki('etl/relatorio','ETL, proveniência e limites')+'.\n'
        text=re.sub(r'^updated:.*$', 'updated: 2026-10-21',text,count=1,flags=re.M)
        index.write_text(text)
    stamp=dt.datetime.now(ZoneInfo('America/Recife')).isoformat(timespec='seconds')
    log=VAULT/'SISTEMA/LOG.md'
    section='\n\n## ['+stamp+'] Conteúdo | ETL e skill Davi Ribas\n\n'
    section+='- Executado o pedido explícito de Mateus: '+wiki('indice','Davi Ribas')+' como base canônica, com fontes brutas preservadas, transcrições tratadas, Q&A temático e pesquisa de clones separada dos ensinamentos do autor.\n'
    section+=f"- Carga: {validation['raw_files']} artefatos brutos, 290 fontes audiovisuais, {validation['qa_notes']} notas temáticas com {validation['qa_questions']} perguntas, mais {validation['qa_source_notes']} notas por fonte com {validation['qa_source_questions']} perguntas. Metadados transitórios saneados constam do manifesto; originais do workspace preservados.\n"
    section+='- Skill instalada em '+str(skill_directory)+' como link para a biblioteca do vault. A consulta lê Q&A/transcrições do vault e atualiza seu índice quando os arquivos mudam.\n'
    section+='- Validação: hashes, schema, referências, tempos e links. Livros/revistas completos e revisão humana dos áudios permanecem lacunas. Instalação em disco não é prova de avaliação pelo autor nem de carregamento por toda sessão já aberta.\n'
    section+='- Proposta: [[REVIEWS/propostas/2026-10-21-davi-ribas-etl-skill]]. Sem alteração de outras skills ou configuração global do aplicativo.\n'
    with log.open('a') as stream: stream.write(section)
    receipt={'destination':str(destination),'skill_path':str(skill_directory),'skill_realpath':str(skill_directory.resolve()),'installed':skill_directory.is_symlink() and (skill_directory/'SKILL.md').is_file(),'thematic_notes':validation['qa_notes'],'thematic_questions':validation['qa_questions'],'source_qa_notes':validation['qa_source_notes'],'source_qa_questions':validation['qa_source_questions'],'total_qa_notes':validation['qa_notes']+validation['qa_source_notes'],'total_questions':validation['qa_questions']+validation['qa_source_questions'],'raw_files':validation['raw_files'],'loaded_at':stamp}
    write_json(destination/'etl/recibo-carga.json',receipt)
    return receipt
