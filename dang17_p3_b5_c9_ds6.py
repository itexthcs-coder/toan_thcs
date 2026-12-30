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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang17_p3_b5_c9_ds6(self):
    colors = ['Đ', 'X', 'V']
    while True:
        p1 = random.choice([3, 4, 5])
        p2 = random.choice([1, 2])
        p3 = random.choice([2, 3, 4])
        m_seq = [random.choice(colors) for _ in range(12)]
        l_seq = [random.choice(colors) for _ in range(12)]
        def calc(seq):
            cd, cx, cv = seq.count('Đ'), seq.count('X'), seq.count('V')
            return cd, cx, cv, p1 * cd + p2 * cx - p3 * cv
        md, mx, mv, sm = calc(m_seq)
        ld, lx, lv, sl = calc(l_seq)
        ans = sm - sl
        kq_str = str(ans)
        if md >= 1 and mx >= 1 and mv >= 1 and ld >= 1 and lx >= 1 and lv >= 1 and ans != 0 and len(kq_str) <= 4:
            break
    ms_tex = ' '.join('$\\text{Đ}$' if c == 'Đ' else c for c in m_seq)
    ls_tex = ' '.join('$\\text{Đ}$' if c == 'Đ' else c for c in l_seq)
    noidungcauhoi = (
        'Minh và Lan chơi trò lấy ngẫu nhiên $1$ viên bi có hoàn lại từ hộp kín gồm bi Đỏ ($\\text{Đ}$), bi Xanh ($X$) và bi Vàng ($V$). '
        'Quy ước mỗi lần lấy được bi $\\text{Đ}$ được cộng $%d$ điểm, bi $X$ được cộng $%d$ điểm, bi $V$ bị trừ $%d$ điểm. '
        'Kết quả $12$ lượt chơi của hai bạn như sau:\\\\\n'
        'Minh: %s\\\\\n'
        'Lan: %s\\\\\n'
        'Tính hiệu số điểm (lấy điểm của Minh trừ đi điểm của Lan) sau $12$ lượt chơi.'
    ) % (p1, p2, p3, ms_tex, ls_tex)
    loigiai = (
        'Minh có $%d$ bi $\\text{Đ}$, $%d$ bi $X$, $%d$ bi $V$ nên tổng điểm của Minh là: $%d \\cdot %d + %d \\cdot %d - %d \\cdot %d = %d$.\\\\\n'
        'Lan có $%d$ bi $\\text{Đ}$, $%d$ bi $X$, $%d$ bi $V$ nên tổng điểm của Lan là: $%d \\cdot %d + %d \\cdot %d - %d \\cdot %d = %d$.\\\\\n'
        'Hiệu số điểm (Minh trừ Lan) là: $%d - (%d) = %d$.'
    ) % (
        md, mx, mv, md, p1, mx, p2, mv, p3, sm,
        ld, lx, lv, ld, p1, lx, p2, lv, p3, sl,
        sm, sl, ans
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
