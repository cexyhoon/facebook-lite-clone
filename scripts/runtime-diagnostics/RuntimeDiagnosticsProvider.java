package com.cexyhoon.cexyfb.diag;

import android.app.Activity;
import android.app.Application;
import android.content.ContentProvider;
import android.content.ContentValues;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.ArrayDeque;
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;

/**
 * Debug-build-only, privacy-limited runtime diagnostics for CexyFB.
 * Records Activity and View structure only. Never reads text, hints,
 * content descriptions, input values, account data, or message contents.
 */
public final class RuntimeDiagnosticsProvider extends ContentProvider {
    private static final String FILE_NAME = "cexyfb-runtime.log";
    private static final long MAX_LOG_BYTES = 1024L * 1024L;
    private static final int MAX_VIEWS_PER_SCAN = 300;
    private static final int MAX_DEPTH = 14;
    private static final Handler MAIN = new Handler(Looper.getMainLooper());
    private static final Object LOCK = new Object();
    private static File logFile;

    @Override
    public boolean onCreate() {
        if (getContext() == null) return false;
        logFile = new File(getContext().getFilesDir(), FILE_NAME);
        write("BOOT package=" + getContext().getPackageName()
                + " sdk=" + android.os.Build.VERSION.SDK_INT);
        Application app = getContext().getApplicationContext() instanceof Application
                ? (Application) getContext().getApplicationContext() : null;
        if (app != null) {
            app.registerActivityLifecycleCallbacks(new Lifecycle());
            write("LIFECYCLE_CALLBACKS registered");
        } else {
            write("ERROR application_context_not_application");
        }
        return true;
    }

    private static void write(String message) {
        synchronized (LOCK) {
            if (logFile == null) return;
            try {
                if (logFile.exists() && logFile.length() > MAX_LOG_BYTES) {
                    File old = new File(logFile.getParentFile(), FILE_NAME + ".1");
                    if (old.exists()) old.delete();
                    if (!logFile.renameTo(old)) logFile.delete();
                }
                String stamp = new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSSZ",
                        Locale.US).format(new Date());
                byte[] line = (stamp + " " + message + "\n")
                        .getBytes(StandardCharsets.UTF_8);
                FileOutputStream out = new FileOutputStream(logFile, true);
                try { out.write(line); out.flush(); } finally { out.close(); }
            } catch (IOException ignored) {
                // Diagnostics must never crash or block the host application.
            }
        }
    }

    private static String idName(View view) {
        int id = view.getId();
        if (id == View.NO_ID) return "no-id";
        try {
            return view.getResources().getResourceEntryName(id);
        } catch (Exception ignored) {
            return "id-0x" + Integer.toHexString(id);
        }
    }

    private static void scan(Activity activity, String phase) {
        try {
            Window window = activity.getWindow();
            View root = window == null ? null : window.getDecorView();
            write("VIEW_SCAN phase=" + phase + " activity=" + activity.getClass().getName()
                    + " root=" + (root == null ? "null" : root.getClass().getName()));
            if (root == null) return;

            ArrayDeque<Node> queue = new ArrayDeque<Node>();
            queue.add(new Node(root, 0));
            int count = 0;
            while (!queue.isEmpty() && count < MAX_VIEWS_PER_SCAN) {
                Node node = queue.removeFirst();
                View view = node.view;
                count++;
                write("VIEW activity=" + activity.getClass().getName()
                        + " depth=" + node.depth
                        + " class=" + view.getClass().getName()
                        + " id=" + idName(view)
                        + " focused=" + view.hasFocus()
                        + " shown=" + view.isShown());
                if (node.depth >= MAX_DEPTH || !(view instanceof ViewGroup)) continue;
                ViewGroup group = (ViewGroup) view;
                int children = group.getChildCount();
                for (int i = 0; i < children && count + queue.size() < MAX_VIEWS_PER_SCAN; i++) {
                    View child = group.getChildAt(i);
                    if (child != null) queue.addLast(new Node(child, node.depth + 1));
                }
            }
            write("VIEW_SCAN_END phase=" + phase + " nodes=" + count
                    + " truncated=" + (!queue.isEmpty()));
        } catch (Throwable error) {
            write("VIEW_SCAN_ERROR phase=" + phase + " type=" + error.getClass().getName());
        }
    }

    private static final class Node {
        final View view;
        final int depth;
        Node(View view, int depth) { this.view = view; this.depth = depth; }
    }

    private static final class Lifecycle implements Application.ActivityLifecycleCallbacks {
        @Override public void onActivityCreated(Activity a, Bundle state) {
            write("ACTIVITY_CREATED " + a.getClass().getName());
        }
        @Override public void onActivityStarted(Activity a) {
            write("ACTIVITY_STARTED " + a.getClass().getName());
        }
        @Override public void onActivityResumed(final Activity a) {
            write("ACTIVITY_RESUMED " + a.getClass().getName());
            // Re-scan while the user navigates from inbox into a thread and focuses
            // the composer. Bloks can update the view tree without resuming Activity.
            final long[] delays = {350L, 1400L, 3200L, 6000L, 10000L,
                    16000L, 24000L, 36000L, 50000L};
            for (final long delay : delays) {
                MAIN.postDelayed(new Runnable() {
                    @Override public void run() {
                        if (!a.isFinishing() && !a.isDestroyed()) {
                            scan(a, "resume+" + delay + "ms");
                        }
                    }
                }, delay);
            }
        }
        @Override public void onActivityPaused(Activity a) {
            write("ACTIVITY_PAUSED " + a.getClass().getName());
        }
        @Override public void onActivityStopped(Activity a) {
            write("ACTIVITY_STOPPED " + a.getClass().getName());
        }
        @Override public void onActivitySaveInstanceState(Activity a, Bundle state) {
            write("ACTIVITY_SAVE_STATE " + a.getClass().getName());
        }
        @Override public void onActivityDestroyed(Activity a) {
            write("ACTIVITY_DESTROYED " + a.getClass().getName());
        }
    }

    @Override public Cursor query(Uri uri, String[] projection, String selection,
                                  String[] selectionArgs, String sortOrder) { return null; }
    @Override public String getType(Uri uri) { return null; }
    @Override public Uri insert(Uri uri, ContentValues values) { return null; }
    @Override public int delete(Uri uri, String selection, String[] selectionArgs) { return 0; }
    @Override public int update(Uri uri, ContentValues values, String selection,
                                String[] selectionArgs) { return 0; }
}
