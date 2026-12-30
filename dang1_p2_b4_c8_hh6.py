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


def bt_dang1_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 3)
    pA, pB, pI = pts
    d = random.choice([4, 6, 8, 10])
    h = d // 2
    noidungcauhoi = ('Xét đoạn thẳng $%s%s$ có độ dài bằng $%d\\text{ cm}$ và điểm $%s$ nào đó trong mặt phẳng.' % (pA, pB, d, pI))
    pair1 = (
        ('\\True Nếu $%s$ là trung điểm của đoạn thẳng $%s%s$ thì $%s$ nằm giữa $%s, %s$ và $%s%s = %s%s = %d\\text{ cm}$' % (pI, pA, pB, pI, pA, pB, pI, pA, pI, pB, h),
         'Đúng. Theo định nghĩa, trung điểm $%s$ nằm giữa $%s, %s$ và cách đều hai đầu mút nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (pI, pA, pB, pI, pA, pI, pB, d, h)),
        ('Chỉ cần $%s%s = %s%s = %d\\text{ cm}$ thì chắc chắn $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pI, pA, pI, pB, h, pI, pA, pB),
         'Sai. Chẳng hạn $%s$ có thể nằm trên đường trung trực nhưng không nằm giữa $%s$ và $%s$ (khi đó $%s%s = %s%s = %d\\text{ cm}$ nhưng $%s, %s, %s$ không thẳng hàng) nên không đủ kết luận.' % (pI, pA, pB, pI, pA, pI, pB, h, pA, pI, pB)),
    )
    pair2 = (
        ('\\True Nếu $%s$ nằm giữa $%s, %s$ và $%s%s = \\dfrac{%s%s}{2}$ thì $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pI, pA, pB, pI, pA, pA, pB, pI, pA, pB),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s + %s%s = %s%s$, kết hợp $%s%s = \\dfrac{%s%s}{2}$ suy ra $%s%s = %s%s = %d\\text{ cm}$, do đó $%s$ là trung điểm.' % (pI, pA, pB, pI, pA, pI, pB, pA, pB, pI, pA, pA, pB, pI, pA, pI, pB, h, pI)),
        ('Nếu $%s$ nằm giữa hai điểm $%s$ và $%s$ thì $%s$ luôn là trung điểm của đoạn thẳng $%s%s$' % (pI, pA, pB, pI, pA, pB),
         'Sai. Điểm nằm giữa nhưng không cách đều hai đầu mút (ví dụ $%s%s = 1\\text{ cm}, %s%s = %d\\text{ cm}$) thì không phải trung điểm.' % (pI, pA, pI, pB, d - 1)),
    )
    pair3 = (
        ('\\True Nếu $%s%s = %s%s = %d\\text{ cm}$ thì $%s$ không thể là trung điểm của đoạn thẳng $%s%s$' % (pI, pA, pI, pB, h + 2, pI, pA, pB),
         'Đúng. Vì $%s%s + %s%s = %d + %d = %d > %d = %s%s$ nên $%s$ không nằm giữa $%s$ và $%s$, do đó $%s$ không là trung điểm của $%s%s$.' % (pI, pA, pI, pB, h + 2, h + 2, 2 * (h + 2), d, pA, pB, pI, pA, pB, pI, pA, pB)),
        ('Mỗi đoạn thẳng $%s%s$ có đúng hai trung điểm phân biệt nằm ở hai phía đối nhau' % (pA, pB),
         'Sai. Mỗi đoạn thẳng có độ dài dương chỉ có duy nhất một trung điểm.' % ()),
    )
    pair4 = (
        ('\\True Nếu $%s$ là trung điểm của $%s%s$ thì tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pI, pA, pB, pI, pA, pI, pB),
         'Đúng. Vì trung điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ chung gốc $%s$ và nằm về hai phía trên đường thẳng $%s%s$, tức là hai tia đối nhau.' % (pI, pA, pB, pI, pA, pI, pB, pI, pA, pB)),
        ('Nếu $%s$ là trung điểm của $%s%s$ thì hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pI, pA, pB, pA, pI, pB, pI),
         'Sai. Hai tia $%s%s$ và $%s%s$ khác gốc ($%s \\neq %s$) nên không phải hai tia đối nhau.' % (pA, pI, pB, pI, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
