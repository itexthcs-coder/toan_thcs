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
def _tikz_wheel_3(deg_green, deg_red, deg_yellow):
    r_outer = 1.65
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    a1 = 90.0
    a2 = a1 + deg_green
    a3 = a2 + deg_red
    for ang, lbl, span in [(a1, 'Xanh', deg_green), (a2, 'Đỏ', deg_red), (a3, 'Vàng', deg_yellow)]:
        ra = math.radians(ang)
        lines.append('\\draw[line width=0.9pt] (0,0)--(%.3f,%.3f);' % (r_outer * math.cos(ra), r_outer * math.sin(ra)))
        mid = math.radians(ang + span / 2.0)
        lines.append('\\node at (%.3f,%.3f) {%s};' % (0.58 * r_outer * math.cos(mid), 0.58 * r_outer * math.sin(mid), lbl))
    lines.append('\\filldraw[fill=black, draw=black] (0,0) circle (0.08);')
    lines.append('\\draw[->, line width=1.4pt] (0,0)--(%.3f,%.3f);' % (0.55 * math.cos(math.radians(a1 + deg_green * 0.45)), 0.55 * math.sin(math.radians(a1 + deg_green * 0.45))))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang16_p4_b6_c9_ds6(self):
    deg_g, deg_r, deg_y = random.choice([(180, 120, 60), (180, 90, 90), (150, 120, 90)])
    while True:
        n = random.choice([40, 50, 80, 100])
        cg = random.randint(int(0.35 * n), int(0.60 * n))
        cr = random.randint(int(0.20 * n), int(0.40 * n))
        cy = n - cg - cr
        if cy >= 5 and cg > cr > cy:
            break
    pic = _tikz_wheel_3(deg_g, deg_r, deg_y)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\nÔ màu & Xanh & Đỏ & Vàng \\\\\n\\hline\nSố lượt & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cg, cr, cy)
    fmt = lambda k: ('\\dfrac{%d}{%d}' % (Fraction(k, n).numerator, Fraction(k, n).denominator), _fmt_dec(Decimal(k * 100) / Decimal(n)))
    fg, pg = fmt(cg)
    fr, pr = fmt(cr)
    fy, py = fmt(cy)
    fgift, pgift = fmt(cg + cy)
    fnoy, pnoy = fmt(n - cy)
    noidungcauhoi = (
        'Trong hội chợ xuân, gian hàng “Vòng quay may mắn” dùng miếng bìa chia $3$ phần tô màu Xanh, Đỏ, Vàng (như hình vẽ): ô Xanh và ô Vàng nhận được quà, ô Đỏ mất lượt. '
        'Sau $%d$ lượt khách quay thu được bảng thống kê:\\\\\n%s\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm (phân số tối giản và phần trăm) của sự kiện mũi tên dừng vào từng ô màu Xanh, Đỏ, Vàng.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Khách hàng nhận được quà” và sự kiện “Mũi tên không dừng vào ô màu Vàng”.\n'
        '\\item Nhận xét về mối liên hệ giữa xác suất thực nghiệm các màu với độ rộng từng phần trên vòng quay.\n'
        '\\end{enumEX}'
    ) % (n, pic, tbl)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác suất thực nghiệm dừng vào từng màu:\\\\\n'
        '- Ô Xanh: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Ô Đỏ: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Ô Vàng: $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item - Số lượt nhận quà (vào Xanh hoặc Vàng) là $%d + %d = %d$, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Số lượt không vào ô Vàng là $%d - %d = %d$, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Phần Xanh có diện tích (góc ở tâm $%d^\\circ$) lớn nhất nên số lần quay trúng nhiều nhất ($%s\\%%$), còn phần Đỏ ($%d^\\circ$) và phần Vàng ($%d^\\circ$) nhỏ hơn nên xác suất thực nghiệm nhỏ hơn.\n'
        '\\end{enumEX}'
    ) % (
        cg, n, fg, pg, cr, n, fr, pr, cy, n, fy, py,
        cg, cy, cg + cy, cg + cy, n, fgift, pgift,
        n, cy, n - cy, n - cy, n, fnoy, pnoy,
        deg_g, pg, deg_r, deg_y
    )
    return _p4_wrap(noidungcauhoi, loigiai)
