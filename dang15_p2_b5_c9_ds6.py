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

def bt_dang15_p2_b5_c9_ds6(self):
    a, b, c = sorted(random.sample([2, 3, 5, 7], 3))
    while True:
        draws = [random.choice([a, b, c]) for _ in range(10)]
        if set(draws) == {a, b, c}:
            break
    noidungcauhoi = (
        'Một hộp kín chứa $12$ tấm thẻ ghi các số nguyên tố chỉ gồm các giá trị $%d, %d, %d$ (mỗi giá trị đều có ít nhất $2$ thẻ). '
        'Thực hiện rút ngẫu nhiên $1$ thẻ rồi trả lại hộp nhiều lần, $10$ lần đầu thu được: $%s$. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (a, b, c, '; '.join(str(x) for x in draws))
    p1 = (
        ('\\True Trong mỗi lần rút, chỉ có đúng $3$ kết quả có thể xảy ra về số ghi trên thẻ là $%d; %d; %d$' % (a, b, c),
         'Đúng. Hộp chỉ chứa các thẻ mang ba giá trị $%d; %d; %d$.' % (a, b, c)),
        ('Trong mỗi lần rút, có thể rút được thẻ ghi số $%d$' % (c + 2),
         'Sai. Hộp không chứa thẻ ghi số $%d$.' % (c + 2)),
    )
    p2 = (
        ('\\True Sự kiện ``Rút được thẻ ghi số nguyên tố\'\' luôn chắc chắn xảy ra trong mọi lần rút',
         'Đúng. Ba số $%d; %d; %d$ đều là số nguyên tố nên mọi thẻ rút ra đều mang số nguyên tố.' % (a, b, c)),
        ('Có thể rút được một thẻ mang hợp số ở lần rút thứ $11$',
         'Sai. Không có thẻ nào mang hợp số trong hộp.'),
    )
    has_2 = (a == 2)
    p3 = (
        ('\\True Nếu rút đồng thời $2$ thẻ từ hộp thì tích hai số trên $2$ thẻ chắc chắn không chia hết cho $11$',
         'Đúng. Không có thẻ nào mang số $11$ (vì các số trong hộp chỉ từ $\\{%d; %d; %d\\}$).' % (a, b, c)),
        ('Nếu rút đồng thời $2$ thẻ từ hộp thì tích hai số trên $2$ thẻ luôn bằng $%d$' % (a * b),
         'Sai. Có thể rút được hai thẻ cùng số $%d$ cho tích $%d$, hoặc các cặp khác.' % (a, a * a)),
    )
    p4 = (
        ('\\True Khi chọn ngẫu nhiên $1$ thẻ ở lần thứ $11$, ta không thể biết chắc chắn trước sẽ rút được số nào trong ba số $%d; %d; %d$' % (a, b, c),
         'Đúng. Vì cả ba số đều có trong hộp nên mỗi lần rút đều ngẫu nhiên không đoán trước được.'),
        ('Vì trong $10$ lần đầu số $%d$ xuất hiện $%d$ lần nên ở lần thứ $11$ chắc chắn lại ra số $%d$' % (draws[0], draws.count(draws[0]), draws[0]),
         'Sai. Số lần xuất hiện trước đó không đảm bảo chắc chắn kết quả của lần rút tiếp theo.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
