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


def bt_dang1_p2_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A', 'I'])
    r1, r2 = random.choice([('x', 'y'), ('m', 'n'), ('a', 'b')])
    pts = random.sample(['P', 'Q', 'C', 'D'], 2)
    pP, pQ = pts
    noidungcauhoi = ('Xét hình vẽ góc $%s%s%s$ với $%s$ là điểm khác $%s$ thuộc tia $%s%s$ và $%s$ là điểm khác $%s$ thuộc tia $%s%s$.' % (r1, v, r2, pP, v, v, r1, pQ, v, v, r2))
    pair1 = (
        ('\\True Đỉnh của góc $%s%s%s$ là điểm $%s$ và hai cạnh của góc là hai tia $%s%s, %s%s$' % (r1, v, r2, v, v, r1, v, r2),
         'Đúng. Theo định nghĩa, góc $%s%s%s$ gồm hai tia chung gốc $%s%s$ và $%s%s$ với đỉnh là $%s$.' % (r1, v, r2, v, r1, v, r2, v)),
        ('Hai cạnh của góc $%s%s%s$ là hai đoạn thẳng $%s%s$ và $%s%s$' % (r1, v, r2, v, pP, v, pQ),
         'Sai. Hai cạnh của góc là hai tia chung gốc $%s%s$ và $%s%s$, không phải hai đoạn thẳng.' % (v, r1, v, r2)),
    )
    pair2 = (
        ('\\True Kí hiệu $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ cùng chỉ góc $%s%s%s$' % (pP, v, pQ, pQ, v, pP, r1, v, r2),
         'Đúng. Vì tia $%s%s$ trùng tia $%s%s$ và tia $%s%s$ trùng tia $%s%s$ nên $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ đều là góc $%s%s%s$.' % (v, pP, v, r1, v, pQ, v, r2, pP, v, pQ, pQ, v, pP, r1, v, r2)),
        ('Kí hiệu $\\widehat{%s%s%s}$ cũng là một cách viết khác của góc $%s%s%s$' % (v, pP, pQ, r1, v, r2),
         'Sai. Chữ cái ở giữa của $\\widehat{%s%s%s}$ là $%s$, chỉ góc có đỉnh $%s$, khác với góc đỉnh $%s$.' % (v, pP, pQ, pP, pP, v)),
    )
    pair3 = (
        ('\\True Hai tia khác gốc (ví dụ tia $%s%s$ và tia $%s%s$) không tạo thành một góc' % (pP, r1, pQ, r2),
         'Đúng. Góc là hình gồm hai tia có chung gốc, nên hai tia khác gốc $%s \\neq %s$ không tạo thành góc.' % (pP, pQ)),
        ('Mọi cặp hai đoạn thẳng bất kì đều tạo thành một góc' % (),
         'Sai. Góc được tạo thành bởi hai tia chung gốc.' % ()),
    )
    pair4 = (
        ('\\True Góc $%s%s%s$ cũng có thể viết ngắn gọn là góc $%s$ (kí hiệu $\\widehat{%s}$) khi không gây nhầm lẫn đỉnh' % (r1, v, r2, v, v),
         'Đúng. Khi tại đỉnh $%s$ chỉ xét một góc duy nhất, ta có thể viết ngắn gọn là góc $%s$ ($\\widehat{%s}$).' % (v, v, v)),
        ('Hai đường thẳng cắt nhau chỉ tạo thành đúng hai tia chung gốc' % (),
         'Sai. Hai đường thẳng cắt nhau tại $%s$ tạo thành $4$ tia chung gốc $%s$.' % (v, v)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
