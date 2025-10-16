from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Campaign, EmailTemplate, Target, CampaignResult

def index(request):
    """Dashboard view showing campaign overview"""
    campaigns = Campaign.objects.all()[:5]  # Show latest 5 campaigns
    total_campaigns = Campaign.objects.count()
    active_campaigns = Campaign.objects.filter(status='active').count()
    
    context = {
        'campaigns': campaigns,
        'total_campaigns': total_campaigns,
        'active_campaigns': active_campaigns,
    }
    return render(request, 'campaigns/index.html', context)

def campaign_list(request):
    """List all campaigns"""
    campaigns = Campaign.objects.all()
    context = {
        'campaigns': campaigns,
    }
    return render(request, 'campaigns/campaign_list.html', context)

def campaign_detail(request, campaign_id):
    """Show detailed view of a specific campaign"""
    campaign = get_object_or_404(Campaign, id=campaign_id)
    templates = campaign.templates.all()
    targets = campaign.targets.all()
    
    context = {
        'campaign': campaign,
        'templates': templates,
        'targets': targets,
    }
    return render(request, 'campaigns/campaign_detail.html', context)

def create_campaign(request):
    """Create a new campaign"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        if name:
            campaign = Campaign.objects.create(
                name=name,
                description=description,
                created_by=request.user if request.user.is_authenticated else None
            )
            messages.success(request, f'Campaign "{name}" created successfully!')
            return redirect('campaigns:campaign_detail', campaign_id=campaign.id)
        else:
            messages.error(request, 'Campaign name is required.')
    
    return render(request, 'campaigns/create_campaign.html')
