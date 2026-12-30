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

def bt_dang5_p2_b5_c9_ds6(self):
    v1, v2, v3 = sorted(random.sample(range(2, 10), 3))
    c1, c2, c3 = random.randint(4, 7), random.randint(4, 7), random.randint(4, 7)
    tot = c1 + c2 + c3
    while True:
        draws = [random.choice([v1, v2, v3]) for _ in range(5)]
        if len(set(draws)) >= 2:
            break
    n_v1 = draws.count(v1)
    n_v3 = draws.count(v3)
    noidungcauhoi = (
        'Trong một hộp có $%d$ tấm thẻ giống nhau gồm $%d$ thẻ ghi số $%d$, $%d$ thẻ ghi số $%d$ và $%d$ thẻ ghi số $%d$. '
        'Rút ngẫu nhiên $1$ thẻ, ghi lại số rồi trả lại vào hộp; thực hiện $5$ lần như vậy được dãy kết quả: $%s$. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (tot, c1, v1, c2, v2, c3, v3, '; '.join(str(x) for x in draws))
    p1 = (
        ('\\True Trong mỗi lần rút, có tất cả $3$ kết quả có thể về số ghi trên thẻ là $%d; %d; %d$' % (v1, v2, v3),
         'Đúng. Các thẻ chỉ mang $3$ giá trị phân biệt là $%d; %d; %d$.' % (v1, v2, v3)),
        ('Trong mỗi lần rút, có tất cả $%d$ kết quả có thể khác nhau về số ghi trên thẻ' % tot,
         'Sai. Nhiều thẻ ghi cùng một số nên chỉ có $3$ giá trị phân biệt.'),
    )
    p2 = (
        ('\\True Trong $5$ lần rút trên, sự kiện ``Rút được thẻ ghi số $%d$\'\' xảy ra đúng $%d$ lần' % (v1, n_v1),
         'Đúng. Số $%d$ xuất hiện $%d$ lần trong dãy $%s$.' % (v1, n_v1, '; '.join(str(x) for x in draws))),
        ('Trong $5$ lần rút trên, sự kiện ``Rút được thẻ ghi số $%d$\'\' xảy ra đúng $%d$ lần' % (v1, n_v1 + 1),
         'Sai. Đếm trực tiếp chỉ có $%d$ lần rút được số $%d$.' % (n_v1, v1)),
    )
    p3 = (
        ('\\True Sự kiện ``Rút được thẻ ghi số $%d$\'\' xảy ra ít nhất $1$ lần trong $5$ lần rút trên' % draws[0],
         'Đúng. Ngay lần rút đầu tiên đã rút được số $%d$.' % draws[0]),
        ('Nếu cả $5$ lần rút đều không ra số $%d$ thì ở lần rút thứ $6$ cũng không bao giờ rút được số $%d$' % (v2, v2),
         'Sai. Thẻ số $%d$ vẫn có trong hộp nên luôn có thể rút được ở lần sau.' % v2),
    )
    missing = [z for z in [v1, v2, v3] if z not in draws]
    if missing:
        m0 = missing[0]
        p4 = (
            ('\\True Trong $5$ lần rút trên, sự kiện ``Không rút được thẻ ghi số $%d$\'\' xảy ra' % m0,
             'Đúng. Số $%d$ không xuất hiện lần nào trong $5$ lần rút đã cho.' % m0),
            ('Trong $5$ lần rút trên, sự kiện ``Rút được thẻ ghi số $%d$\'\' đã xảy ra' % m0,
             'Sai. Không có lần nào trong $5$ lần rút ra số $%d$.' % m0),
        )
    else:
        p4 = (
            ('\\True Cả ba số $%d; %d; %d$ đều đã xuất hiện ít nhất một lần trong $5$ lần rút trên' % (v1, v2, v3),
             'Đúng. Cả ba giá trị $%d; %d; %d$ đều có mặt trong dãy kết quả.' % (v1, v2, v3)),
            ('Tổng các số rút được trong $5$ lần trên lớn hơn $%d$' % (sum(draws) + 5),
             'Sai. Tổng $5$ số rút được là $%d$, nhỏ hơn $%d$.' % (sum(draws), sum(draws) + 5)),
        )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
