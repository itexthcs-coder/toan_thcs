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


def bt_dang17_p4_b1_c9_ds6(self):
    s1 = random.randint(4, 7)
    n1 = 10 - s1
    s2 = random.randint(6, 10)
    n2 = 15 - s2
    tot_s = s1 + s2
    tot_n = n1 + n2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (0.85);\n'
        '\\node at (0,0.15) {\\textbf{S}};\n'
        '\\node at (0,-0.25) {\\scriptsize (Sấp)};\n'
        '\\draw[line width=1pt] (2.8,0) circle (0.85);\n'
        '\\node at (2.8,0.15) {\\textbf{N}};\n'
        '\\node at (2.8,-0.25) {\\scriptsize (Ngửa)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Bạn An thực hiện thí nghiệm gieo một đồng xu gồm hai mặt sấp ($S$) và ngửa ($N$) như hình minh họa qua hai đợt:\\\\\n%s\n'
        '- Đợt $1$: gieo $10$ lần và ghi bằng vạch kiểm đếm: Mặt sấp: %s; Mặt ngửa: %s.\\\\\n'
        '- Đợt $2$: gieo tiếp $15$ lần thì thu được $%d$ lần mặt sấp và phần còn lại là mặt ngửa.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bạn An đã sử dụng phương pháp thu thập dữ liệu nào? Hãy chuyển kết quả của cả hai đợt thành một bảng số liệu thống kê tổng hợp.\n'
        '\\item Trong tổng số $25$ lần gieo, mặt nào xuất hiện nhiều hơn và chiếm tỉ lệ bao nhiêu phần trăm?\n'
        '\\end{enumEX}'
    ) % (tikz, '/' * s1, '/' * n1, s2)
    if tot_s > tot_n:
        win_txt = 'mặt sấp xuất hiện nhiều hơn mặt ngửa ($%d > %d$)' % (tot_s, tot_n)
        win_v = tot_s
    else:
        win_txt = 'mặt ngửa xuất hiện nhiều hơn mặt sấp ($%d > %d$)' % (tot_n, tot_s)
        win_v = tot_n
    pct = _fmt_dec((Decimal(win_v * 100) / Decimal(25)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bạn An đã sử dụng phương pháp \\textbf{làm thí nghiệm}.\\\\\n'
        'Ở đợt $1$: mặt sấp $%d$ lần, mặt ngửa $%d$ lần. Ở đợt $2$: mặt sấp $%d$ lần, mặt ngửa $15 - %d = %d$ lần.\\\\\n'
        'Bảng số liệu tổng hợp cả hai đợt:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Mặt đồng xu & Đợt $1$ & Đợt $2$ & Tổng cộng \\\\\n'
        '\\hline\n'
        'Mặt sấp & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Mặt ngửa & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Trong $25$ lần gieo, %s, chiếm tỉ lệ $\\dfrac{%d}{25} \\cdot 100\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (s1, n1, s2, s2, n2, s1, s2, tot_s, n1, n2, tot_n, win_txt, win_v, pct)
    return _p4_wrap(noidungcauhoi, loigiai)
