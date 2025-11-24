
/* jQuery Treed Plugin - Version corrigée + tri (dossiers d'abord puis alphabétique) */
(function ($) {
    $.fn.treed = function (options) {
        var settings = $.extend({
            openedClass: 'fa-folder-open',
            closedClass: 'fa-folder',
            sort: true,                 // active le tri
            caseInsensitive: true       // tri insensible à la casse
        }, options || {});

        // --- Utilitaires de tri ---
        function getNodeLabel($li) {
            // Priorité au texte du lien direct, sinon texte du li (nettoyé)
            var $a = $li.children('a:first');
            var label = ($a.length ? $a.text() : $li.clone()         // clone pour éviter d'inclure les enfants
                .children('ul, i.indicator').remove().end().text())
                .trim();

            if (settings.caseInsensitive) label = label.toLowerCase();
            return label;
        }

        function isFolder($li) {
            // Un dossier est un <li> qui possède un sous-<ul>
            return $li.children('ul').length > 0;
        }

        function sortUl($ul) {
            var $items = $ul.children('li');

            // Tri stable : dossiers d'abord, puis par label alphabétique
            var arr = $items.get().map(function (li) {
                var $li = $(li);
                return {
                    $li: $li,
                    folder: isFolder($li),
                    label: getNodeLabel($li)
                };
            });

            arr.sort(function (a, b) {
                // Dossiers avant fichiers
                if (a.folder !== b.folder) return a.folder ? -1 : 1;
                // Alphabétique
                if (a.label < b.label) return -1;
                if (a.label > b.label) return 1;
                return 0;
            });

            // Réinjection dans le DOM dans l'ordre trié
            $.each(arr, function (_, item) { $ul.append(item.$li); });

            // Tri récursif sur les sous-niveaux
            arr.forEach(function (item) {
                var $sub = item.$li.children('ul');
                if ($sub.length) sortUl($sub);
            });
        }

        return this.each(function () {
            var $tree = $(this);
            $tree.addClass('treed');

            // TRI global (facultatif) avant d'initialiser les comportements
            if (settings.sort) {
                // Si la racine est un <ul>, on trie
                if ($tree.is('ul')) sortUl($tree);
                // Sinon, si le plugin est appliqué sur un conteneur, on trie ses <ul> enfants
                else $tree.find('ul').each(function () { sortUl($(this)); });
            }

            // Initialisation des branches (li qui ont un sous-ul)
            $tree.find('li').has('ul').each(function () {
                var $branch = $(this);

                // Ajout de l'icône si elle n'existe pas déjà
                if ($branch.children('i.indicator').length === 0) {
                    $branch.prepend('<i class="indicator fa ' + settings.closedClass + '" aria-hidden="true"></i>');
                }

                $branch.addClass('branch collapsed');

                // Masquer uniquement le sous-UL
                $branch.children('ul').hide();

                // Gestion du clic sur la branche
                $branch.on('click', function (e) {
                    if (this === e.target) {
                        var icon = $(this).children('i.indicator:first');
                        $(this).toggleClass('expanded collapsed');

                        if ($(this).hasClass('expanded')) {
                            icon.removeClass(settings.closedClass).addClass(settings.openedClass);
                            $(this).children('ul').slideDown();
                        } else {
                            icon.removeClass(settings.openedClass).addClass(settings.closedClass);
                            $(this).children('ul').slideUp();
                        }
                    }
                });
            });

            // Clic sur l'icône -> délégation vers la branche
            $tree.on('click', '.branch .indicator', function () {
                $(this).closest('li').click();
            });

            // Clic sur lien ou bouton dans la branche
            $tree.on('click', '.branch > a, .branch > button', function (e) {
                e.preventDefault();
                $(this).closest('li').click();
            });
        });
    };
})(jQuery);
