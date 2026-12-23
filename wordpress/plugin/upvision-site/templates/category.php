<?php
/** Blog category archive: same look as the Tipy listing (dark heading, article cards, pagination, audit band). */
if (!defined('ABSPATH')) exit;
get_header();
global $wp_query;
$name = single_cat_title('', false);
$lead = upv_cat_desc();
$page = max(1, (int) get_query_var('paged'));
$pages = max(1, (int) $wp_query->max_num_pages);
?>
<main id="content" class="upvt upv-page upv-ref upv-cat">
  <section class="upv-ref-hero upv-page-hero upv-tone-dark">
    <div class="upv-ref-wrap">
      <p class="upv-ref-eb"><a href="<?php echo esc_url(upv_url('/tipy/')); ?>"><?php echo esc_html(upv_t('Tipy')); ?></a></p>
      <h1 class="upv-ref-h1"><?php echo esc_html($name); ?></h1>
      <?php if ($lead) : ?><p class="upv-ref-lead"><?php echo esc_html($lead); ?></p><?php endif; ?>
    </div>
  </section>
  <section class="upv-ref-body upv-tone-white"><div class="upvt-wrap">
    <p class="upvt-count upv-cat-count"><?php echo esc_html(upv_count_label((int) $wp_query->found_posts)); ?></p>
    <div class="upvt-grid upvt-grid-tips"><?php foreach ($wp_query->posts as $p) echo upv_article_card($p->ID); ?></div>
    <?php echo upv_pagination($page, $pages, fn($n) => get_pagenum_link($n)); ?>
  </div></section>
  <?php echo upv_cta_band('Chcete, aby sme sa pozreli na vaše kampane?', 'Povedzte nám, čo chcete dosiahnuť, a navrhneme vám konkrétny postup.'); ?>
</main>
<?php get_footer();
