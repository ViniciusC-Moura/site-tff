const adicionarTag = document.getElementById('admin-adicionar-tag');
const dialogTag = document.getElementById('admin-tag-dialog');
const formularioTag = document.getElementById('admin-tag-form');
const dialogEscolhaTags = document.getElementById('admin-tag-escolha-dialog');
const contadorTags = document.getElementById('admin-tag-contador');

function atualizarContadorTags() {
    if (!dialogEscolhaTags || !contadorTags) return;
    const quantidade = dialogEscolhaTags.querySelectorAll('input[name="tags"]:checked').length;
    contadorTags.textContent = quantidade
        ? `(${quantidade} ${quantidade === 1 ? 'selecionada' : 'selecionadas'})`
        : '';
}

document.getElementById('admin-abrir-tags')?.addEventListener('click', () => {
    dialogEscolhaTags.showModal();
});

for (const id of ['admin-fechar-tags', 'admin-concluir-tags']) {
    document.getElementById(id)?.addEventListener('click', () => dialogEscolhaTags.close());
}

dialogEscolhaTags?.addEventListener('change', atualizarContadorTags);
atualizarContadorTags();

if (adicionarTag && dialogTag && formularioTag) {
    const erroTag = document.getElementById('admin-tag-erro');
    const nomeTag = document.getElementById('admin-nome-tag');

    adicionarTag.addEventListener('click', (event) => {
        event.preventDefault();
        erroTag.hidden = true;
        dialogTag.showModal();
        nomeTag.focus();
    });

    document.getElementById('admin-tag-cancelar').addEventListener('click', () => {
        dialogTag.close();
    });

    formularioTag.addEventListener('submit', async (event) => {
        event.preventDefault();
        erroTag.hidden = true;

        try {
            const resposta = await fetch(formularioTag.action, {
                method: 'POST',
                body: new FormData(formularioTag),
                credentials: 'same-origin',
                headers: { Accept: 'application/json' },
            });
            const dados = await resposta.json();
            if (!resposta.ok) {
                throw new Error(dados.errors?.[0] || 'Não foi possível adicionar a tag.');
            }

            const lista = document.getElementById('id_tags') || document.getElementById('admin-tags-lista');
            const item = document.createElement('div');
            const rotulo = document.createElement('label');
            const checkbox = document.createElement('input');
            checkbox.type = 'checkbox';
            checkbox.name = 'tags';
            checkbox.value = dados.id;
            checkbox.id = `id_tag_nova_${dados.id}`;
            checkbox.checked = true;
            rotulo.htmlFor = checkbox.id;
            rotulo.append(checkbox, document.createTextNode(` ${dados.nome}`));
            item.append(rotulo);
            lista.append(item);
            document.getElementById('admin-sem-tags')?.remove();
            atualizarContadorTags();

            formularioTag.reset();
            dialogTag.close();
            dialogEscolhaTags.showModal();
        } catch (error) {
            erroTag.textContent = error.message || 'Não foi possível adicionar a tag.';
            erroTag.hidden = false;
        }
    });
}
