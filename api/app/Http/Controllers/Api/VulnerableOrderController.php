<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\Order;
use Illuminate\Http\JsonResponse;
use Illuminate\Support\Facades\Gate;

class VulnerableOrderController extends Controller
{
    public function show(int $id): JsonResponse
    {
        abort_unless(app()->environment('local'), 404);

        $order = Order::findOrFail($id);

        Gate::authorize('view', $order);

        return response()->json($order);
    }
}
