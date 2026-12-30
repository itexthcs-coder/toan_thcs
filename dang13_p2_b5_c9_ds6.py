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

def bt_dang13_p2_b5_c9_ds6(self):
    # Pick 4 distinct ints: 2 odd, 2 even so C(4,2)=6 unordered pairs
    evens = sorted(random.sample([2, 4, 6, 8], 2))
    odds = sorted(random.sample([1, 3, 5, 7], 2))
    cards = sorted(evens + odds)
    pairs_2 = [(cards[i], cards[j]) for i in range(4) for j in range(i + 1, 4)]
    even_sum = [pr for pr in pairs_2 if (pr[0] + pr[1]) % 2 == 0]
    even_prod = [pr for pr in pairs_2 if (pr[0] * pr[1]) % 2 == 0]
    thresh = sum(cards) // 2
    gt_t = [pr for pr in pairs_2 if pr[0] + pr[1] > thresh]
    noidungcauhoi = 'Một hộp có $4$ tấm thẻ ghi các số $%s$. Lấy đồng thời ngẫu nhiên $2$ tấm thẻ từ hộp (không kể thứ tự). Xét tính đúng sai của các khẳng định sau:' % ('; '.join(str(x) for x in cards))
    p1 = (
        ('\\True Có tất cả $6$ kết quả có thể xảy ra (gồm $6$ cặp số khác nhau)',
         'Đúng. Các cặp $2$ thẻ có thể là: %s ($6$ cặp).' % (', '.join('$(%d; %d)$' % pr for pr in pairs_2))),
        ('Có tất cả $4$ kết quả có thể xảy ra',
         'Sai. Chọn $2$ trong $4$ thẻ có $6$ cặp kết quả.'),
    )
    p2 = (
        ('\\True Có đúng $2$ kết quả để sự kiện ``Tổng hai số trên hai thẻ là số chẵn\'\' xảy ra',
         'Đúng. Tổng chẵn khi cả hai cùng chẵn $(%d; %d)$ hoặc cả hai cùng lẻ $(%d; %d)$, gồm $2$ cặp.' % (evens[0], evens[1], odds[0], odds[1])),
        ('Có đúng $3$ kết quả để sự kiện ``Tổng hai số trên hai thẻ là số chẵn\'\' xảy ra',
         'Sai. Chỉ có $2$ cặp có tổng là số chẵn.'),
    )
    p3 = (
        ('\\True Có $%d$ kết quả để sự kiện ``Tích hai số trên hai thẻ là số chẵn\'\' xảy ra' % len(even_prod),
         'Đúng. Trừ cặp hai số lẻ $(%d; %d)$, $5$ cặp còn lại đều có tích chẵn.' % (odds[0], odds[1])),
        ('Mọi cặp $2$ thẻ lấy ra đều có tích là số chẵn',
         'Sai. Cặp hai thẻ lẻ $(%d; %d)$ có tích là số lẻ.' % (odds[0], odds[1])),
    )
    p4 = (
        ('\\True Có $%d$ kết quả để sự kiện ``Tổng hai số lớn hơn $%d$\'\' xảy ra' % (len(gt_t), thresh),
         'Đúng. Liệt kê các cặp có tổng $> %d$ gồm $%d$ cặp.' % (thresh, len(gt_t))),
        ('Sự kiện ``Tổng hai số nhỏ hơn $%d$\'\' không thể xảy ra' % (cards[0] + cards[1] + 2),
         'Sai. Cặp $(%d; %d)$ có tổng bằng $%d < %d$.' % (cards[0], cards[1], cards[0] + cards[1], cards[0] + cards[1] + 2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
