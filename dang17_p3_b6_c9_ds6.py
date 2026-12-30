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
def _tikz_wheel_4():
    r_outer = 1.72
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
        '\\draw[line width=0.9pt] (-%.2f,0)--(%.2f,0);' % (r_outer, r_outer),
        '\\draw[line width=0.9pt] (0,-%.2f)--(0,%.2f);' % (r_outer, r_outer),
        '\\node[align=center] at (0.72,0.72) {\\scriptsize Phiếu\\\\\\scriptsize $100$k};',
        '\\node[align=center] at (-0.72,0.72) {\\scriptsize Phiếu\\\\\\scriptsize $50$k};',
        '\\node[align=center] at (-0.72,-0.72) {\\scriptsize Quà\\\\\\scriptsize nhỏ};',
        '\\node[align=center] at (0.72,-0.72) {\\scriptsize Mất\\\\\\scriptsize lượt};',
        '\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.14);',
        '\\end{tikzpicture}',
        '\\end{center}',
    ]
    return '\n'.join(lines)

def bt_dang17_p3_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100, 120, 150])
        p_voucher = random.choice([25, 30, 35, 40, 45, 50, 55, 60])
        if (n * p_voucher) % 100 != 0:
            continue
        tot_v = (n * p_voucher) // 100
        v100 = random.randint(5, tot_v - 5)
        v50 = tot_v - v100
        rem = n - tot_v
        gift = random.randint(8, rem - 8)
        miss = rem - gift
        if v50 >= 5 and miss >= 8:
            break
    dec_v = _fmt_dec(Decimal(p_voucher) / Decimal(100))
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\nKết quả & Phiếu $100$k & Phiếu $50$k & Quà nhỏ & Mất lượt \\\\\n\\hline\nSố lượt & $%d$ & $?$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (v100, gift, miss)
    noidungcauhoi = (
        'Một siêu thị tổ chức trò chơi quay thưởng với vòng quay chia $4$ phần như hình vẽ qua $%d$ lượt khách tham gia và lập bảng thống kê (còn thiếu ô Phiếu $50$k):\\\\\n%s\n%s\n'
        'Biết xác suất thực nghiệm của sự kiện “Khách quay trúng phiếu giảm giá (Phiếu $100$k hoặc Phiếu $50$k)” bằng $%s$. '
        'Hỏi có bao nhiêu lượt khách đã quay trúng Phiếu $50$k?'
    ) % (n, _tikz_wheel_4(), tbl, dec_v)
    loigiai = (
        'Tổng số lượt khách quay trúng phiếu giảm giá ($100$k hoặc $50$k) là: $%d \\cdot %s = %d$ (lượt).\\\\\n'
        'Số lượt khách quay trúng Phiếu $50$k là: $%d - %d = %d$ (lượt).'
    ) % (n, dec_v, tot_v, tot_v, v100, v50)
    return _p3_wrap(noidungcauhoi, str(v50), loigiai)
