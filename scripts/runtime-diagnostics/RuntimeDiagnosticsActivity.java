package com.cexyhoon.cexyfb.diag;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

/** Debug-only screen for viewing and sharing privacy-limited runtime structure logs. */
public final class RuntimeDiagnosticsActivity extends Activity {
    private static final int MAX_READ_BYTES = 1024 * 1024;
    private TextView logView;
    private String currentLog = "";

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setTitle("CexyFB Diagnostics");

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(16), dp(16), dp(16), dp(16));

        TextView heading = new TextView(this);
        heading.setText("Runtime diagnostics");
        heading.setTextSize(20);
        root.addView(heading, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        TextView note = new TextView(this);
        note.setText("Structural Activity/View information only. Message text, typed input, passwords and account values are not collected.");
        note.setTextSize(13);
        LinearLayout.LayoutParams noteParams = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        noteParams.topMargin = dp(8);
        root.addView(note, noteParams);

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        Button refresh = new Button(this);
        refresh.setText("Refresh");
        refresh.setOnClickListener(v -> loadLog());
        actions.addView(refresh, new LinearLayout.LayoutParams(0,
                ViewGroup.LayoutParams.WRAP_CONTENT, 1));

        Button copy = new Button(this);
        copy.setText("Copy");
        copy.setOnClickListener(v -> {
            ClipboardManager manager = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            if (manager != null) manager.setPrimaryClip(ClipData.newPlainText("CexyFB diagnostics", currentLog));
        });
        actions.addView(copy, new LinearLayout.LayoutParams(0,
                ViewGroup.LayoutParams.WRAP_CONTENT, 1));

        Button share = new Button(this);
        share.setText("Share");
        share.setOnClickListener(v -> {
            Intent send = new Intent(Intent.ACTION_SEND);
            send.setType("text/plain");
            send.putExtra(Intent.EXTRA_SUBJECT, "CexyFB runtime diagnostics");
            send.putExtra(Intent.EXTRA_TEXT, currentLog);
            startActivity(Intent.createChooser(send, "Share diagnostics log"));
        });
        actions.addView(share, new LinearLayout.LayoutParams(0,
                ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        root.addView(actions);

        ScrollView scroll = new ScrollView(this);
        logView = new TextView(this);
        logView.setTextIsSelectable(true);
        logView.setTextSize(11);
        logView.setPadding(dp(8), dp(8), dp(8), dp(8));
        scroll.addView(logView);
        root.addView(scroll, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));

        setContentView(root);
        loadLog();
    }

    private int dp(int value) {
        return (int) (value * getResources().getDisplayMetrics().density + 0.5f);
    }

    private void loadLog() {
        File file = new File(getFilesDir(), "cexyfb-runtime.log");
        if (!file.isFile()) {
            currentLog = "No diagnostics log found yet. Close and reopen CexyFB, wait a few seconds, then tap Refresh.";
            logView.setText(currentLog);
            return;
        }
        try {
            FileInputStream input = new FileInputStream(file);
            ByteArrayOutputStream output = new ByteArrayOutputStream();
            try {
                byte[] buffer = new byte[8192];
                int total = 0;
                int count;
                while ((count = input.read(buffer)) != -1 && total < MAX_READ_BYTES) {
                    int accepted = Math.min(count, MAX_READ_BYTES - total);
                    output.write(buffer, 0, accepted);
                    total += accepted;
                }
            } finally {
                input.close();
            }
            currentLog = output.toString("UTF-8");
            File rotated = new File(getFilesDir(), "cexyfb-runtime.log.1");
            if (rotated.isFile()) {
                FileInputStream old = new FileInputStream(rotated);
                ByteArrayOutputStream previous = new ByteArrayOutputStream();
                try {
                    byte[] buffer = new byte[8192];
                    int count;
                    while ((count = old.read(buffer)) != -1 && previous.size() < MAX_READ_BYTES) {
                        int accepted = Math.min(count, MAX_READ_BYTES - previous.size());
                        previous.write(buffer, 0, accepted);
                    }
                } finally {
                    old.close();
                }
                currentLog = previous.toString("UTF-8") + "\n--- current log ---\n" + currentLog;
            }
            logView.setText(currentLog);
        } catch (IOException error) {
            currentLog = "Could not read diagnostics log: " + error.getClass().getSimpleName();
            logView.setText(currentLog);
        }
    }
}
