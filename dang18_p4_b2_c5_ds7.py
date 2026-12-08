# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
import random
import math
from fractions import Fraction as frac
from random import randint, choice, shuffle, sample
from PyQt5.QtGui import QTextCursor, QFont, QIcon, QTextDocument, QPixmap, QBrush, QColor, QPainter, QPen
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal, QPropertyAnimation, pyqtProperty
import hashlib
import uuid
import os
from sympy import Eq, solve, Lt, simplify, collect
import numpy as np
from math import factorial, degrees
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar, QComboBox, QSpinBox, QHBoxLayout, QTableWidget, QTableWidgetItem, QSplashScreen, QStackedWidget, QScrollArea, QSlider, QDoubleSpinBox, QGroupBox
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from collections import Counter
import itertools
from itertools import combinations
from functools import wraps
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def fmt_vn(val, dec_places=None):
    if dec_places is not None:
        d = Decimal(str(val)).quantize(Decimal('1.' + '0'*dec_places if dec_places > 0 else '1'), rounding=ROUND_HALF_UP)
        s = str(d)
    else:
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_space(n):
    return "{:,}".format(int(n)).replace(",", "\\,")

def bt_dang18_p4_b2_c5_ds7(self):
    # Dạng 18 (Ứng dụng thực tế): Nông nghiệp & Cơ cấu sử dụng đất
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        area_tot = random.choice([50, 75, 100])
        p_lua, p_caq, p_rau, p_ao = 48, 32, 12, 8
        s_lua = fmt_vn(area_tot * p_lua / 100)
        s_caq = fmt_vn(area_tot * p_caq / 100)
        s_rau = fmt_vn(area_tot * p_rau / 100)
        s_ao = fmt_vn(area_tot * p_ao / 100)

        ns_lua = random.choice([6, 7])
        ns_caq = random.choice([14, 15, 16])
        ns_rau = random.choice([18, 20])

        q_lua = area_tot * p_lua / 100 * ns_lua
        q_caq = area_tot * p_caq / 100 * ns_caq
        q_rau = area_tot * p_rau / 100 * ns_rau
        q_tot = q_lua + q_caq + q_rau

        ang1 = 90 - p_lua * 3.6
        ang2 = ang1 - p_caq * 3.6
        ang3 = ang2 - p_rau * 3.6
        m1, m2, m3, m4 = (90+ang1)/2, (ang1+ang2)/2, (ang2+ang3)/2, (ang3-270)/2

        tikz_str = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "  \\draw[line width=1pt, fill=white] (0,0) -- (90:2.1) arc (90:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!12] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!28] (0,0) -- (%s:2.1) arc (%s:%s:2.1) -- cycle;\n"
            "  \\draw[line width=1pt, fill=black!45] (0,0) -- (%s:2.1) arc (%s:-270:2.1) -- cycle;\n"
            "  \\node at (%s:1.35) {$48\\%%$};\n"
            "  \\node at (%s:1.35) {$32\\%%$};\n"
            "  \\node at (%s:1.35) {$12\\%%$};\n"
            "  \\draw[line width=0.8pt] (%s:1.9) -- (%s:2.35);\n"
            "  \\node at (%s:2.6) {$8\\%%$};\n"
            "  \\fill (0,0) circle (1pt);\n"
            "  \\draw[line width=1pt, fill=white] (2.9,1.2) rectangle (3.25,1.44); \\node[right] at (3.32,1.32) {Trồng lúa};\n"
            "  \\draw[line width=1pt, fill=black!12] (2.9,0.6) rectangle (3.25,0.84); \\node[right] at (3.32,0.72) {Cây ăn quả};\n"
            "  \\draw[line width=1pt, fill=black!28] (2.9,0.0) rectangle (3.25,0.24); \\node[right] at (3.32,0.12) {Rau màu};\n"
            "  \\draw[line width=1pt, fill=black!45] (2.9,-0.6) rectangle (3.25,-0.36); \\node[right] at (3.32,-0.48) {Ao thủy sản};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        ) % (round(ang1,2), round(ang1,2), round(ang1,2), round(ang2,2),
             round(ang2,2), round(ang2,2), round(ang3,2),
             round(ang3,2), round(ang3,2),
             round(m1,2), round(m2,2), round(m3,2), round(m4,2), round(m4,2), round(m4,2))

        noidungcauhoi = (
            "Một hợp tác xã có tổng diện tích đất canh tác là $%s\\text{ ha}$, được quy hoạch cơ cấu sử dụng theo biểu đồ hình quạt tròn dưới đây:\\\\*\n"
            "%s\n"
            "a) Tính diện tích đất dành cho mỗi loại hình canh tác của hợp tác xã.\\\\*\n"
            "b) Biết năng suất thu hoạch trung bình trên mỗi hecta của lúa là $%s$ tấn, cây ăn quả là $%s$ tấn và rau màu là $%s$ tấn. Tính tổng sản lượng nông sản trồng trọt (không tính thủy sản) của hợp tác xã đó."
            % (area_tot, tikz_str, ns_lua, ns_caq, ns_rau)
        )

        loigiai = (
            "\\begin{enumEX}[a)]{1}\n"
            "\\item Diện tích đất dành cho từng loại hình là:\\\\*\n"
            "- Trồng lúa: $%s \\cdot 48\\%% = %s$ ($\\text{ha}$).\\\\*\n"
            "- Cây ăn quả: $%s \\cdot 32\\%% = %s$ ($\\text{ha}$).\\\\*\n"
            "- Rau màu: $%s \\cdot 12\\%% = %s$ ($\\text{ha}$).\\\\*\n"
            "- Ao thủy sản: $%s \\cdot 8\\%% = %s$ ($\\text{ha}$).\n"
            "\\item Sản lượng thu hoạch của từng loại cây trồng là:\\\\*\n"
            "- Sản lượng lúa: $%s \\cdot %s = %s$ (tấn).\\\\*\n"
            "- Sản lượng cây ăn quả: $%s \\cdot %s = %s$ (tấn).\\\\*\n"
            "- Sản lượng rau màu: $%s \\cdot %s = %s$ (tấn).\\\\*\n"
            "Tổng sản lượng nông sản trồng trọt là: $%s + %s + %s = %s$ (tấn)."
            "\\end{enumEX}"
            % (area_tot, s_lua, area_tot, s_caq, area_tot, s_rau, area_tot, s_ao,
               s_lua, ns_lua, fmt_vn(q_lua),
               s_caq, ns_caq, fmt_vn(q_caq),
               s_rau, ns_rau, fmt_vn(q_rau),
               fmt_vn(q_lua), fmt_vn(q_caq), fmt_vn(q_rau), fmt_vn(q_tot))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
