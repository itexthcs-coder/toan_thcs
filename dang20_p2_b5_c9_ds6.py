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

def bt_dang20_p2_b5_c9_ds6(self):
    def gen_seq(k_blk):
        while True:
            chunks = ['NNN'] * k_blk + [random.choice(['N', 'NN', 'S', 'NS']) for _ in range(5)]
            random.shuffle(chunks)
            s = 'S'.join(chunks)
            if 18 <= len(s) <= 24:
                return s
    km = random.choice([2, 3])
    kl = 1 if km == 2 else random.choice([1, 2])
    sm = gen_seq(km)
    sl = gen_seq(kl)
    nm_N = sm.count('N')
    nl_N = sl.count('N')
    noidungcauhoi = (
        'Mai và Linh cùng thực hiện trò chơi gieo một đồng xu liên tiếp và ghi lại dãy mặt xuất hiện ($S$: sấp, $N$: ngửa). '
        'Quy ước mỗi cụm gồm đúng $3$ lần liên tiếp ra mặt $N$ (tách biệt nhau) được tính $1$ điểm; ai nhiều điểm hơn là người thắng. Kết quả thu được:\\\\\n'
        'Mai: %s\\\\\nLinh: %s\\\\\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (' '.join(list(sm)), ' '.join(list(sl)))
    p1 = (
        ('\\True Mai đạt được $%d$ điểm từ các cụm $3$ lần liên tiếp ra mặt $N$' % km,
         'Đúng. Trong dãy kết quả của Mai có đúng $%d$ cụm $NNN$.' % km),
        ('Mai đạt được $%d$ điểm từ các cụm $3$ lần liên tiếp ra mặt $N$' % (km + 2),
         'Sai. Đếm trực tiếp dãy của Mai chỉ có $%d$ cụm $NNN$.' % km),
    )
    p2 = (
        ('\\True Linh đạt được $%d$ điểm từ các cụm $3$ lần liên tiếp ra mặt $N$' % kl,
         'Đúng. Trong dãy kết quả của Linh có đúng $%d$ cụm $NNN$.' % kl),
        ('Linh đạt nhiều điểm hơn Mai trong trò chơi trên',
         'Sai. Linh chỉ được $%d$ điểm, ít hơn Mai ($%d$ điểm).' % (kl, km)),
    )
    p3 = (
        ('\\True Với kết quả trên, sự kiện ``Mai thắng\'\' xảy ra và sự kiện ``Linh thắng\'\' không xảy ra',
         'Đúng. Mai đạt $%d$ điểm $> %d$ điểm của Linh nên Mai thắng.' % (km, kl)),
        ('Với kết quả trên, hai bạn hòa điểm nhau',
         'Sai. Mai đạt $%d$ điểm còn Linh đạt $%d$ điểm.' % (km, kl)),
    )
    p4 = (
        ('\\True Tổng số lần mặt Ngửa ($N$) xuất hiện ở bài của Mai là $%d$ lần' % nm_N,
         'Đúng. Đếm số chữ $N$ trong dãy của Mai được $%d$ lần.' % nm_N),
        ('Ở dãy của Linh, mặt Ngửa ($N$) không hề xuất hiện lần nào',
         'Sai. Mặt Ngửa vẫn xuất hiện $%d$ lần ở dãy của Linh.' % nl_N),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
