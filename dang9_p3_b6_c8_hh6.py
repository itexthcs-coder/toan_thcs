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


def bt_dang9_p3_b6_c8_hh6(self):
    # (180 - x) = k * (90 - x) -> x = (90*k - 180)/(k-1) -> muon x in (0,90):
    # (180 - x) = k * (x - 90): 180 - x = k*x - 90*k => (k+1)*x = 90*(k+2)
    # Chon k in {2, 3, 4, 5, 8}:
    # k=2: 3x=360 -> x=120; k=3: 4x=450 -> 112,5 (4 chars? wait: 112,5 is 5 chars!); k=5: 6x=630 -> 105; k=8: 9x=900 -> 100
    # Hoac (x - 90) vs (180 - x) hoac (180 - x) = k * x => x = 180/(k+1)
    mode = random.choice(['bet_tu', 'bet_k'])
    if mode == 'bet_tu':
        k, x_ans = random.choice([(2, 120), (5, 105), (8, 100), (1, 135)])
        v = random.choice(['A', 'M', 'O'])
        noidungcauhoi = ('Tìm số đo (theo đơn vị độ) của góc tù $\\widehat{%s}$, biết rằng hiệu giữa số đo góc bẹt với góc $\\widehat{%s}$ bằng $\\dfrac{1}{%d}$ lần hiệu giữa góc $\\widehat{%s}$ với số đo góc vuông.' % (v, v, k, v)) if k != 1 else ('Tìm số đo (theo đơn vị độ) của góc tù $\\widehat{%s}$, biết rằng hiệu giữa góc bẹt với góc $\\widehat{%s}$ bằng hiệu giữa góc $\\widehat{%s}$ với số đo góc vuông.' % (v, v, v))
        # Kiem tra: 180 - x = (1/k)*(x - 90) => k*(180 - x) = x - 90 => 180k + 90 = (k+1)x => x = 90*(2k+1)/(k+1)
        # Khoan! Voi 180 - x = (x - 90)/k:
        # k=2 => x = 90*5/3 = 150!
        # k=5 => x = 90*11/6 = 165!
        # k=8 => x = 90*17/9 = 170!
        # k=1 => x = 90*3/2 = 135!
        x_ans = 90 * (2 * k + 1) // (k + 1)
        kq_str = str(x_ans)
        loigiai = ('Gọi số đo góc $\\widehat{%s}$ là $x^\\circ$ ($90 < x < 180$).\\\\\nTheo đề bài ta có: $180 - x = %s(x - 90) \\Rightarrow %d(180 - x) = x - 90 \\Rightarrow %d x = %d \\Rightarrow x = %d$.\\\\\nVậy đáp án là $%d$.' % (v, ('\\dfrac{1}{%d}' % k) if k > 1 else '', k, k + 1, 90 * (2 * k + 1), x_ans, x_ans))
    else:
        # 180 - x = k * x => (k+1)x = 180
        k = random.choice([2, 3, 4, 5, 8, 9, 11, 14])
        x_ans = 180 // (k + 1)
        v = random.choice(['B', 'N', 'I'])
        noidungcauhoi = ('Tìm số đo (theo đơn vị độ) của góc $\\widehat{%s}$, biết rằng số đo cần bù thêm để góc $\\widehat{%s}$ thành góc bẹt gấp $%d$ lần số đo góc $\\widehat{%s}$.' % (v, v, k, v))
        kq_str = str(x_ans)
        loigiai = ('Gọi số đo góc $\\widehat{%s}$ là $x^\\circ$. Theo đề bài: $180 - x = %d x \\Rightarrow %d x = 180 \\Rightarrow x = %d$.\\\\\nVậy đáp án là $%d$.' % (v, k, k + 1, x_ans, x_ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
