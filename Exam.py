import os
import csv
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.formrecognizer import DocumentAnalysisClient

def analyze_all_lab_reports():
    try:
        # --- 1. CONFIGURAÇÃO ---
        load_dotenv()
        endpoint = os.getenv("YOUR_ENDPOINT")
        key = os.getenv("YOUR_KEY")

        # **AÇÃO NECESSÁRIA**: Cole aqui os 10 URLs SAS que você gerou.
        # Certifique-se de que cada URL está entre aspas e separado por uma vírgula.
        list_of_form_urls = [
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_01.pdf?sp=r&st=2025-10-20T17:02:15Z&se=2025-10-21T01:17:15Z&spr=https&sv=2024-11-04&sr=b&sig=5ScW5U4RnylD8oLjVA5AL9mUAwmkC%2BULH7GipWTYpEo%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_02.pdf?sp=r&st=2025-10-20T17:06:20Z&se=2025-10-21T01:21:20Z&spr=https&sv=2024-11-04&sr=b&sig=Jgf32d88mVLO4yDkbJc%2FxZ9rbupeHetYYXqhWuHCPPE%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_03.pdf?sp=r&st=2025-10-20T17:06:43Z&se=2025-10-21T01:21:43Z&spr=https&sv=2024-11-04&sr=b&sig=ndPjilsjV%2FRyFym5NiZddxRbmBJ%2FucxHtMIrm3%2FmRBs%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_04.pdf?sp=r&st=2025-10-20T17:07:04Z&se=2025-10-21T01:22:04Z&spr=https&sv=2024-11-04&sr=b&sig=jBFIQreR8DbQtOaCLKFaEKjf0MmpdwRpemAM%2FMUvAQg%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_05.pdf?sp=r&st=2025-10-20T17:07:25Z&se=2025-10-21T01:22:25Z&spr=https&sv=2024-11-04&sr=b&sig=T9QwpaWYVl27p%2FG%2B1ywEYfMnZ9nesH5lwKOgTnONqwk%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_06.pdf?sp=r&st=2025-10-20T17:07:38Z&se=2025-10-21T01:22:38Z&spr=https&sv=2024-11-04&sr=b&sig=0GV63hXwlIkKTTMkDaP%2BCL9IInMNL0tpevPDrq22CG0%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_07.pdf?sp=r&st=2025-10-20T17:07:56Z&se=2025-10-21T01:22:56Z&spr=https&sv=2024-11-04&sr=b&sig=Bh5fr%2FPiG6BmE3UcXeY09ui5IVVFJXR3BLJOE2rUOSQ%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_08.pdf?sp=r&st=2025-10-20T17:08:11Z&se=2025-10-21T01:23:11Z&spr=https&sv=2024-11-04&sr=b&sig=6MPd5K4CUoZMSHeDOZchM9MGaFKeABbcxLLtMex123k%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_09.pdf?sp=r&st=2025-10-20T17:08:27Z&se=2025-10-21T01:23:27Z&spr=https&sv=2024-11-04&sr=b&sig=Y7CkZYWbehjIFnflxuptdnfaWbkMSytvRXmJR05EyzA%3D",
            "https://sthub5572378372861981131.blob.core.windows.net/documents/laudo_evolucao_realista_10.pdf?sp=r&st=2025-10-20T17:08:46Z&se=2025-10-21T01:23:46Z&spr=https&sv=2024-11-04&sr=b&sig=1v25gadMgv%2BXs2q4b3zTjzdGVd6zX9iu9f0PgdyPmMo%3D"
        ]

        # Abre (ou cria) um ficheiro CSV para guardar todos os resultados.
        with open('resultados_exames.csv', 'w', newline='', encoding='utf-8') as output_file:
            csv_writer = csv.writer(output_file)
            
            # Escreve a linha de cabeçalho no ficheiro CSV.
            header = ['DataExame', 'Documento', 'Exame', 'Resultado', 'Unidade', 'Referencia', 'Status']
            csv_writer.writerow(header)

            document_analysis_client = DocumentAnalysisClient(
                endpoint=endpoint, credential=AzureKeyCredential(key)
            )

            # --- 2. LOOP DE ANÁLISE ---
            # Itera sobre cada URL da sua lista.
            for i, form_url in enumerate(list_of_form_urls):
                print(f"\nA analisar documento {i + 1}/{len(list_of_form_urls)}: {form_url.split('/')[-1].split('?')[0]}...")

                poller = document_analysis_client.begin_analyze_document_from_url("prebuilt-document", form_url)
                result = poller.result()

                # Extrai a data da coleta diretamente do conteúdo do documento.
                data_coleta = ""
                for kv_pair in result.key_value_pairs:
                    if kv_pair.key and kv_pair.key.content == "Data do Coleta:":
                        data_coleta = kv_pair.value.content if kv_pair.value else ""
                        break
                
                # Extrai o nome do ficheiro do URL.
                nome_documento = form_url.split('/')[-1].split('?')[0]

                # Itera sobre as tabelas encontradas no documento.
                for table in result.tables:
                    # Reconstrói a tabela para facilitar a leitura.
                    table_data = [["" for _ in range(table.column_count)] for _ in range(table.row_count)]
                    for cell in table.cells:
                        if cell.row_index < len(table_data) and cell.column_index < len(table_data[0]):
                           table_data[cell.row_index][cell.column_index] = cell.content

                    # Escreve cada linha da tabela (exceto o cabeçalho) no ficheiro CSV.
                    for row in table_data[1:]: # Pula a linha de cabeçalho da tabela do PDF
                        # Garante que a linha tem o número correto de colunas.
                        if len(row) >= 5: # Exame, Resultado, Unidade, Referencia, Status
                            # Monta a linha completa para o CSV.
                            csv_row = [data_coleta, nome_documento] + row[:5]
                            csv_writer.writerow(csv_row)
            
            print("\nAnálise concluída! Os resultados foram guardados no ficheiro 'resultados_exames.csv'.")

    except Exception as ex:
        print(f"Ocorreu um erro: {ex}")

if __name__ == "__main__":
    analyze_all_lab_reports()
