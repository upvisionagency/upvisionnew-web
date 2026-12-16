<?php
/** Page not found: says so in the visitor's language and offers the services, the main sections and the free audit. */
if (!defined('ABSPATH')) exit;
get_header();
$svc = ['sluzby/google-ads', 'sluzby/meta-ads', 'sluzby/seo', 'sluzby/socialne-siete', 'sluzby/video-reklamy', 'sluzby/weby-a-eshopy', 'sluzby/ai-riesenia', 'sluzby/analytika', 'sluzby/branding'];
$more = ['sluzby', 'referencie', 'cennik', 'tipy', 'kontakt'];
$links = function (array $paths): string {
    $out = '';
    foreach ($paths as $path) {
        $p = upv_page($path);
        if (!$p || $p->post_status !== 'publish') continue;
        $out .= '<li><a href="' . esc_url(get_permalink($p)) . '">' . esc_html(get_the_title($p)) . upv_icon('arrow-up-right', 16) . '</a></li>';
    }
    return $out;
};
?>
<main id="content" class="upvt upv-page upv-ref upv-404">
  <section class="upv-ref-hero upv-page-hero upv-tone-dark">
    <div class="upv-ref-wrap">
      <p class="upv-ref-eb">404</p>
      <h1 class="upv-ref-h1"><?php echo esc_html(upv_t('Túto stránku sme nenašli')); ?></h1>
      <p class="upv-ref-lead"><?php echo esc_html(upv_t('Adresa sa možno zmenila alebo stránka už neexistuje. Vyberte si nižšie, kam chcete pokračovať, alebo si rovno vyžiadajte bezplatný audit.')); ?></p>
      <p class="upv-404-cta">
        <a class="upv-jobp-cta" href="<?php echo esc_url(upv_url('/kontakt/')); ?>"><?php echo esc_html(upv_t('Bezplatný audit')); ?><?php echo upv_icon('arrow-right', 18); ?></a>
        <a class="upv-404-home" href="<?php echo esc_url(upv_url('/')); ?>"><?php echo esc_html(upv_t('Späť na úvodnú stránku')); ?></a>
      </p>
    </div>
  </section>
  <section class="upv-ref-body upv-tone-white"><div class="upv-ref-wrap upv-404-grid">
    <nav aria-label="<?php echo esc_attr(upv_t('Služby')); ?>"><h2><?php echo esc_html(upv_t('Služby')); ?></h2><ul><?php echo $links($svc); ?></ul></nav>
    <nav aria-label="<?php echo esc_attr(upv_t('Možno hľadáte')); ?>"><h2><?php echo esc_html(upv_t('Možno hľadáte')); ?></h2><ul><?php echo $links($more); ?></ul></nav>
  </div></section>
</main>
<?php
get_footer();
