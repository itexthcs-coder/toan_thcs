import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang20_p4_b3_c8_hh6(self):
    oa_10 = random.choice([15, 18, 22])
    ab_10 = random.choice([12, 16, 20])
    ob_10 = oa_10 + ab_10
    oc_10 = random.choice([20, 24, 26])
    cd_10 = random.choice([14, 18, 22])
    od_10 = oc_10 + cd_10
    oa_d = Decimal(str(oa_10)) / Decimal('10')
    ob_d = Decimal(str(ob_10)) / Decimal('10')
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    oc_d = Decimal(str(oc_10)) / Decimal('10')
    od_d = Decimal(str(od_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    ac_d = oa_d + oc_d
    bd_d = ob_d + od_d
    ad_d = oa_d + od_d
    bc_d = ob_d + oc_d
    diff_d = ad_d - bc_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0.6,0);\n'
        '\\coordinate (A) at (1.8,0);\n'
        '\\coordinate (O) at (3.2,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (D) at (5.8,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\node[left] at (0,0) {$x$ (Tây)};\n'
        '\\node[right] at (6.4,0) {$y$ (Đông)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Trên một tuyến quốc lộ thẳng $xy$ lấy ngã tư $O$ làm mốc chuẩn. Về hướng Tây (tia $Ox$) đặt hai trạm $A, B$ cách mốc $O$ lần lượt là $OA = %s\\text{ km}$ và $OB = %s\\text{ km}$. '
        'Về hướng Đông (tia $Oy$) đặt hai trạm $C, D$ cách mốc $O$ lần lượt là $OC = %s\\text{ km}$ và $OD = %s\\text{ km}$ (như hình vẽ).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính khoảng cách $AB$ giữa hai trạm hướng Tây và khoảng cách $CD$ giữa hai trạm hướng Đông.\n'
        '\\item Tính các khoảng cách $AC$, $BD$, $AD$, $BC$ và cho biết chặng đi thẳng từ $A$ đến $D$ dài hơn hoặc ngắn hơn chặng đi thẳng từ $B$ đến $C$ là bao nhiêu kilômét?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(oa_d), _fmt_dec(ob_d), _fmt_dec(oc_d), _fmt_dec(od_d), tikz)
    if ad_d > bc_d:
        cmp_text = 'Vì $%s > %s$ nên chặng từ $A$ đến $D$ dài hơn chặng từ $B$ đến $C$ là: $%s - %s = %s\\text{ (km)}$.' % (_fmt_dec(ad_d), _fmt_dec(bc_d), _fmt_dec(ad_d), _fmt_dec(bc_d), _fmt_dec(diff_d))
    elif ad_d == bc_d:
        cmp_text = 'Vì $%s = %s$ nên hai chặng từ $A$ đến $D$ và từ $B$ đến $C$ có độ dài bằng nhau.' % (_fmt_dec(ad_d), _fmt_dec(bc_d))
    else:
        cmp_text = 'Vì $%s < %s$ nên chặng từ $A$ đến $D$ ngắn hơn chặng từ $B$ đến $C$ là: $%s - %s = %s\\text{ (km)}$.' % (_fmt_dec(ad_d), _fmt_dec(bc_d), _fmt_dec(bc_d), _fmt_dec(ad_d), _fmt_dec(bc_d - ad_d))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên tia $Ox$, vì $OA < OB$ ($%s < %s$) nên trạm $A$ nằm giữa $O$ và $B$, suy ra $AB = OB - OA = %s - %s = %s\\text{ (km)}$.\\\\\n'
        'Trên tia $Oy$, vì $OC < OD$ ($%s < %s$) nên trạm $C$ nằm giữa $O$ và $D$, suy ra $CD = OD - OC = %s - %s = %s\\text{ (km)}$.\n'
        '\\item Vì hai hướng Tây ($Ox$) và Đông ($Oy$) là hai tia đối nhau gốc $O$ nên điểm $O$ nằm giữa mọi trạm bên Tây với mọi trạm bên Đông:\\\\\n'
        '- $AC = OA + OC = %s + %s = %s\\text{ (km)}$.\\\\\n'
        '- $BD = OB + OD = %s + %s = %s\\text{ (km)}$.\\\\\n'
        '- $AD = OA + OD = %s + %s = %s\\text{ (km)}$.\\\\\n'
        '- $BC = OB + OC = %s + %s = %s\\text{ (km)}$.\\\\\n'
        '%s\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(oa_d), _fmt_dec(ob_d), _fmt_dec(ob_d), _fmt_dec(oa_d), _fmt_dec(ab_d), _fmt_dec(oc_d), _fmt_dec(od_d), _fmt_dec(od_d), _fmt_dec(oc_d), _fmt_dec(cd_d), _fmt_dec(oa_d), _fmt_dec(oc_d), _fmt_dec(ac_d), _fmt_dec(ob_d), _fmt_dec(od_d), _fmt_dec(bd_d), _fmt_dec(oa_d), _fmt_dec(od_d), _fmt_dec(ad_d), _fmt_dec(ob_d), _fmt_dec(oc_d), _fmt_dec(bc_d), cmp_text)
    return _p4_wrap(noidungcauhoi, loigiai)
