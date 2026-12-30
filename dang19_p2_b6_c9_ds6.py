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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')
def bt_dang19_p2_b6_c9_ds6(self):
    while True:
        n_pairs = random.choice([20, 25, 40])
        ke = random.randint(int(0.6 * n_pairs), n_pairs - 2)
        ko = n_pairs - ke
        if ke > ko:
            break
    fe = Fraction(ke, n_pairs)
    fo = Fraction(ko, n_pairs)
    pct_e = _fmt_dec(Decimal(ke * 100) / Decimal(n_pairs))
    pct_o = _fmt_dec(Decimal(ko * 100) / Decimal(n_pairs))
    s_fe = '\\dfrac{%d}{%d}' % (fe.numerator, fe.denominator)
    s_fo = '\\dfrac{%d}{%d}' % (fo.numerator, fo.denominator)
    noidungcauhoi = (
        'Trong “Trò chơi xúc xắc” cho hai người chơi $E$ và $O$: ở mỗi lần gieo đồng thời hai con xúc xắc, '
        'nếu tích số chấm là số chẵn thì $E$ được $1$ điểm, nếu tích số chấm là số lẻ thì $O$ được $1$ điểm; ai đạt $20$ điểm trước là thắng. '
        'Tổng hợp kết quả chơi của $%d$ cặp học sinh trong lớp thấy có $%d$ ván $E$ thắng và $%d$ ván $O$ thắng. Xét tính đúng sai của các khẳng định sau:'
    ) % (n_pairs, ke, ko)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “$E$ thắng” là $%s$ (hay $%s\\%%$)' % (s_fe, pct_e),
             'Đúng. Tỉ số số ván $E$ thắng trên tổng số cặp chơi là $\\dfrac{%d}{%d} = %s = %s\\%%$.' % (ke, n_pairs, s_fe, pct_e)),
            ('Xác suất thực nghiệm của sự kiện “$E$ thắng” bằng $50\\%$',
             'Sai. Trong thí nghiệm trên, $E$ thắng $\\dfrac{%d}{%d} = %s\\%%$.' % (ke, n_pairs, pct_e)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “$O$ thắng” là $%s$ (hay $%s\\%%$)' % (s_fo, pct_o),
             'Đúng. $\\dfrac{%d}{%d} = %s = %s\\%%$.' % (ko, n_pairs, s_fo, pct_o)),
            ('Xác suất thực nghiệm của sự kiện “$O$ thắng” lớn hơn $\\dfrac{1}{2}$',
             'Sai. $O$ chỉ thắng $%s\\%% < 50\\%%$.' % pct_o),
        ],
        [
            ('\\True Tổng xác suất thực nghiệm của hai sự kiện “$E$ thắng” và “$O$ thắng” bằng $1$',
             'Đúng. Vì mỗi ván đều phân định rõ $E$ thắng hoặc $O$ thắng nên $\\dfrac{%d}{%d} + \\dfrac{%d}{%d} = 1$.' % (ke, n_pairs, ko, n_pairs)),
            ('Tổng xác suất thực nghiệm của hai sự kiện “$E$ thắng” và “$O$ thắng” lớn hơn $1$',
             'Sai. Tổng luôn bằng $1$.'),
        ],
        [
            ('\\True Tích hai số chấm là số lẻ chỉ xảy ra khi cả hai con xúc xắc đều ra số lẻ, nên $E$ có lợi thế ghi điểm hơn $O$',
             'Đúng. Tích hai số chấm lẻ chỉ khi cả hai mặt đều lẻ ($3 \\cdot 3 = 9$ trong $36$ khả năng), còn tích chẵn chiếm tới $27$ khả năng nên $E$ dễ thắng hơn.'),
            ('Trong mỗi lượt gieo, khả năng $E$ được điểm và khả năng $O$ được điểm hoàn toàn bằng nhau',
             'Sai. Có tới $27$ cặp cho tích chẵn so với $9$ cặp cho tích lẻ nên $E$ dễ ghi điểm hơn.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
