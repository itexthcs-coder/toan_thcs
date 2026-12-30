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


def bt_dang11_p2_b5_c8_hh6(self):
    v = random.choice(['O', 'I', 'M'])
    m = random.choice([2, 3, 4])
    tot_rays = m + 2
    tot_angles = tot_rays * (tot_rays - 1) // 2
    non_straight = tot_angles - 1
    noidungcauhoi = ('Cho đường thẳng $xy$ và điểm $%s$ nằm trên đường thẳng $xy$. Từ điểm $%s$, vẽ thêm $%d$ tia phân biệt nằm cùng về một phía của đường thẳng $xy$ và không trùng với hai tia $%sx, %sy$.' % (v, v, m, v, v))
    pair1 = (
        ('\\True Tổng số tia phân biệt chung gốc $%s$ có trên hình vẽ là $%d$ tia' % (v, tot_rays),
         'Đúng. Trên đường thẳng $xy$ có $2$ tia đối nhau $%sx, %sy$, cộng với $%d$ tia vẽ thêm thành $2 + %d = %d$ (tia).' % (v, v, m, m, tot_rays)),
        ('Tổng số tia phân biệt chung gốc $%s$ có trên hình vẽ là $%d$ tia' % (v, m + 1),
         'Sai. Điểm $%s$ chia đường thẳng $xy$ thành $2$ tia nên tổng số tia là $%d + 2 = %d$ (tia).' % (v, m, tot_rays)),
    )
    pair2 = (
        ('\\True Kể cả góc bẹt, số góc có đỉnh $%s$ trên hình vẽ bằng $%d$ góc' % (v, tot_angles),
         'Đúng. Số góc tạo bởi $%d$ tia chung gốc $%s$ là $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (tot_rays, v, tot_rays, tot_rays - 1, tot_angles)),
        ('Kể cả góc bẹt, số góc có đỉnh $%s$ trên hình vẽ bằng $%d$ góc' % (v, m * (m - 1) // 2),
         'Sai. Còn phải tính thêm các cặp tia ghép với hai tia $%sx, %sy$; tổng cộng có $\\dfrac{%d \\cdot %d}{2} = %d$ góc.' % (v, v, tot_rays, tot_rays - 1, tot_angles)),
    )
    pair3 = (
        ('\\True Trong tất cả các góc đỉnh $%s$, có đúng $1$ góc bẹt và $%d$ góc không phải góc bẹt' % (v, non_straight),
         'Đúng. Vì $%d$ tia vẽ thêm nằm cùng phía với $xy$ nên chỉ có cặp hai tia đối nhau duy nhất là $%sx, %sy$ tạo $1$ góc bẹt; còn lại $%d - 1 = %d$ góc không bẹt.' % (m, v, v, tot_angles, non_straight)),
        ('Trên hình vẽ có nhiều hơn $1$ góc bẹt có đỉnh $%s$' % v,
         'Sai. Các tia vẽ thêm đều nằm cùng một phía đường thẳng $xy$ nên không có thêm cặp tia đối nhau nào, chỉ có duy nhất $1$ góc bẹt $\\widehat{x%sy}$.' % v),
    )
    pair4 = (
        ('\\True Nếu không xét góc bẹt $\\widehat{x%sy}$, mỗi tia trong $%d$ tia vẽ thêm đều nằm trong góc $\\widehat{x%sy}$? Không, góc bẹt không xét điểm trong; còn mỗi tia vẽ thêm tạo với hai tia $%sx, %sy$ đúng $2$ góc nhọn hoặc tù' % (v, m, v, v, v),
         'Đúng.' % ()),
        ('Tổng số góc tạo bởi chỉ $%d$ tia vẽ thêm là $%d$ góc' % (m, tot_angles),
         'Sai.' % ()),
    )
    # Replace pair4 with ultra clean statement
    pair4 = (
        ('\\True Nếu chỉ xét $%d$ tia vẽ thêm thì số góc tạo bởi các tia đó bằng $%d$ góc' % (m, m * (m - 1) // 2),
         'Đúng. $%d$ tia vẽ thêm tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (m, m, m - 1, m * (m - 1) // 2)),
        ('Hai tia bất kì trong $%d$ tia vẽ thêm tạo thành một góc bẹt' % m,
         'Sai. Vì $%d$ tia vẽ thêm nằm cùng phía đường thẳng $xy$ nên không có hai tia nào đối nhau.' % m),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
