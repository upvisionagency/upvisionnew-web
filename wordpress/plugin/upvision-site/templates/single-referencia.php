<?php
/** Reference detail: mirrors the Lovable route /referencia/$slug (dark hero, numbered chapters, quote, more references). */
if (!defined('ABSPATH')) exit;
get_header();
while (have_posts()) : the_post();
    $id = get_the_ID();
    $slug = get_post_field('post_name', $id);
    $client = (string) get_post_meta($id, 'upv_client', true) ?: get_the_title();
    $category = (string) get_post_meta($id, 'upv_service', true);
    $tag = (string) get_post_meta($id, 'upv_tag', true);
    $stats = upv_meta_json($id, 'upv_stats');
    $quote = upv_meta_json($id, 'upv_quote') ?: null;
    $full = $slug === 'ppc-reklamy-pre-x-bionic';
    $lead = $full ? upv_t('Ako sme pre prémiovú športovú značku postavili výkonnostný systém na Meta Ads a Google Ads, riadený podľa reálnej návratnosti investície.') : get_the_excerpt();
    $content = apply_filters('the_content', get_the_content());
    // Descriptive H1 (service, client, result): the post's own upv_h1 field wins, else the shared list keyed by the Slovak slug.
    $h1 = trim((string) get_post_meta($id, 'upv_h1', true));
    if ($h1 === '') {
        $h1map = (array) require UPV_DIR . 'includes/ref-h1-data.php';
        $sk_id = (int) apply_filters('wpml_object_id', $id, 'upv_referencia', true, 'sk');
        $sk_slug = (string) get_post_field('post_name', $sk_id ?: $id);
        if (isset($h1map[$sk_slug])) $h1 = upv_t($h1map[$sk_slug]);
    }
    [$h1a, $h1b] = array_pad(explode(': ', $h1, 2), 2, '');
    ?>
<main id="content" class="upvt upv-page upv-ref">
  <section class="upv-ref-hero upv-page-hero upv-tone-dark">
    <div class="upv-ref-wrap">
      <?php echo str_replace('upvt-crumbs', 'upv-crumbs', upv_breadcrumbs([upv_t('Referencie') => upv_url('/referencie/'), $client => ''])); ?>
      <p class="upv-ref-eb"><?php echo esc_html(upv_t('Referencia')); ?> · <?php echo esc_html($category); ?></p>
      <?php if ($h1 !== '') : ?><h1 class="upv-ref-h1 upv-ref-h1-long upv-dt"><span class="upv-line"><?php echo esc_html($h1a . ($h1b !== '' ? ':' : '')); ?></span><?php if ($h1b !== '') : ?><span class="upv-line upv-hl-line"><span class="upv-hl"><?php echo esc_html($h1b); ?></span></span><?php endif; ?></h1>
      <?php else : ?><h1 class="upv-ref-h1 upv-dt"><span class="upv-line"><?php echo esc_html($full ? 'X-BIONIC:' : $client); ?></span><?php if ($full) : ?><span class="upv-line upv-hl-line"><span class="upv-hl"><?php echo upv_t('Výkon bez kompromisov'); ?></span></span><?php endif; ?></h1><?php endif; ?>
      <?php if ($lead) : ?><p class="upv-ref-lead"><?php echo esc_html($lead); ?></p><?php endif; ?>
      <div class="upv-ref-kids">
        <div class="upv-ref-meta"><span><?php echo esc_html($category); ?></span><span><?php echo esc_html($tag); ?></span><?php if ($ind = upv_ref_industry($id)) : ?><span class="upv-ref-ind"><?php echo esc_html(upv_t('Odvetvie')); ?>: <a href="<?php echo esc_url(get_permalink($ind)); ?>"><?php echo esc_html(get_the_title($ind)); ?></a></span><?php endif; ?></div>
        <?php if (has_post_thumbnail()) the_post_thumbnail('full', ['class' => 'upv-ref-img', 'alt' => get_the_title(), 'fetchpriority' => 'high']); ?>
        <?php if ($stats) : ?><div class="upv-ref-stats<?php echo count($stats) >= 3 ? ' upv-ref-stats-3' : ''; ?>">
          <?php foreach ($stats as $s) : ?><div class="upv-ref-stat upv-glow"><span class="upv-ref-stat-ic"><?php echo upv_stat_icon((string) ($s['l'] ?? '')); ?></span>
            <p class="upv-ref-stat-v upv-count upv-num"><?php echo esc_html((string) ($s['v'] ?? '')); ?></p><p class="upv-ref-stat-l"><?php echo esc_html((string) ($s['l'] ?? '')); ?></p></div><?php endforeach; ?>
        </div><?php endif; ?>
      </div>
    </div>
  </section>
  <section class="upv-ref-body upv-tone-white"><div class="upv-ref-wrap"><div class="upv-ref-chapters"><?php echo upv_case_study($content, $category); ?></div></div></section>
  <?php if ($quote && !empty($quote['text'])) : ?>
  <section class="upv-ref-quote upv-tone-soft"><div class="upv-ref-wrap"><figure><blockquote>„<?php echo esc_html($quote['text']); ?>“</blockquote>
    <?php if (!empty($quote['name'])) : ?><figcaption><p class="upv-ref-qn"><?php echo esc_html($quote['name']); ?></p><?php if (!empty($quote['role'])) : ?><p class="upv-ref-qr"><?php echo esc_html($quote['role']); ?></p><?php endif; ?></figcaption><?php endif; ?>
  </figure></div></section>
  <?php endif; ?>
  <section class="upv-ref-more upv-tone-dark"><div class="upv-ref-wrap">
    <div class="upv-ref-more-h"><h2><?php echo upv_t('Ďalšie referencie'); ?></h2><a class="upv-obtn upv-obtn-dark" href="<?php echo esc_url(upv_url('/referencie/')); ?>"><?php echo upv_t('Všetky referencie'); ?><?php echo upv_icon('arrow-up-right', 16); ?></a></div>
    <?php echo upv_ref_showcase($id); ?>
  </div></section>
  <?php echo upv_cta_band('Chcete podobné výsledky?'); ?>
</main>
<?php endwhile;
get_footer();
