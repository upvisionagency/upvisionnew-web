<?php
/** Job ad detail (/pracovna-pozicia/<slug>/): dark hero with the key facts, the ad text and the application form. */
if (!defined('ABSPATH')) exit;
get_header();
while (have_posts()) : the_post();
    $id = get_the_ID();
    $facts = upv_job_facts($id);
    $lead = has_excerpt() ? get_the_excerpt() : '';
    ?>
<main id="content" class="upvt upv-page upv-ref upv-jobp">
  <section class="upv-ref-hero upv-page-hero upv-tone-dark">
    <div class="upv-ref-wrap">
      <?php echo str_replace('upvt-crumbs', 'upv-crumbs', upv_breadcrumbs([upv_t('Kariéra') => upv_url('/kariera/'), get_the_title() => ''])); ?>
      <p class="upv-ref-eb"><?php echo upv_t('Kariéra'); ?></p>
      <h1 class="upv-ref-h1 upv-jobp-h1"><?php the_title(); ?></h1>
      <?php if ($lead) : ?><p class="upv-ref-lead"><?php echo esc_html($lead); ?></p><?php endif; ?>
      <?php if ($facts) : ?><dl class="upv-jobp-facts"><?php foreach ($facts as $k => $v) : ?><div><dt><?php echo esc_html($k); ?></dt><dd><?php echo esc_html($v); ?></dd></div><?php endforeach; ?></dl><?php endif; ?>
      <a class="upv-jobp-cta" href="#mam-zaujem"><?php echo upv_t('Mám záujem'); ?><?php echo upv_icon('arrow-right', 18); ?></a>
    </div>
  </section>
  <section class="upv-ref-body upv-tone-white"><div class="upv-ref-wrap"><div class="upv-jobp-body"><?php the_content(); ?></div></div></section>
  <section class="upv-jobp-apply upv-tone-light" id="mam-zaujem"><div class="upv-ref-wrap"><div class="upv-jobp-grid">
    <div><h2><?php echo upv_t('Máte záujem? Ozvite sa!'); ?></h2><p><?php echo upv_t('Napíšte nám pár viet o sebe a pridajte odkaz na životopis alebo profil. Ozveme sa vám.'); ?></p>
      <a class="upv-obtn" href="<?php echo esc_url(upv_url('/kariera/')); ?>"><?php echo upv_t('Všetky pozície'); ?><?php echo upv_icon('arrow-up-right', 16); ?></a></div>
    <?php echo upv_job_form(get_the_title()); ?>
  </div></div></section>
</main>
<?php endwhile;
get_footer();
