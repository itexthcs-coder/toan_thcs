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

def bt_dang17_p2_b5_c9_ds6(self):
    colors = ['X', 'Đ', 'V']
    while True:
        minh = [random.choice(colors) for _ in range(10)]
        khoa = [random.choice(colors) for _ in range(10)]
        dm, dk = minh.count('Đ'), khoa.count('Đ')
        if dm != dk and 2 <= dm <= 6 and 2 <= dk <= 6 and 'X' in minh and 'V' in minh:
            break
    win_name = 'Minh' if dm > dk else 'Khoa'
    lose_name = 'Khoa' if dm > dk else 'Minh'
    noidungcauhoi = (
        'Một hộp kín đựng $5$ viên bi màu xanh ($X$), $3$ viên bi màu đỏ ($\\text{Đ}$) và $2$ viên bi màu vàng ($V$) có cùng kích thước. '
        'Minh và Khoa lần lượt lấy ngẫu nhiên $1$ viên bi, xem màu rồi trả lại vào hộp. Sau $10$ lượt chơi, ai lấy được nhiều viên bi đỏ hơn sẽ thắng. '
        'Kết quả $10$ lượt của hai bạn:\\\\\n'
        'Minh: %s\\\\\nKhoa: %s\\\\\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (' '.join(minh), ' '.join(khoa))
    p1 = (
        ('\\True Mỗi lần lấy $1$ viên bi từ hộp có $3$ kết quả có thể về màu sắc là xanh, đỏ hoặc vàng',
         'Đúng. Trong hộp chỉ có $3$ màu bi là xanh, đỏ và vàng.'),
        ('Vì có $10$ viên bi trong hộp nên mỗi lần rút có tới $10$ màu sắc khác nhau có thể xảy ra',
         'Sai. Các viên bi cùng màu cho cùng kết quả màu nên chỉ có $3$ kết quả về màu sắc.'),
    )
    p2 = (
        ('\\True Trong $10$ lượt chơi, Minh lấy được $%d$ viên bi đỏ và Khoa lấy được $%d$ viên bi đỏ' % (dm, dk),
         'Đúng. Đếm chữ $\\text{Đ}$ trong hai dãy kết quả được Minh $%d$ lần và Khoa $%d$ lần.' % (dm, dk)),
        ('Trong $10$ lượt chơi, hai bạn lấy được số viên bi đỏ bằng nhau',
         'Sai. Minh lấy được $%d$ viên bi đỏ, Khoa lấy được $%d$ viên bi đỏ.' % (dm, dk)),
    )
    p3 = (
        ('\\True Với kết quả trên, sự kiện ``%s thắng\'\' xảy ra' % win_name,
         'Đúng. Vì $%d > %d$ nên %s lấy được nhiều bi đỏ hơn và giành chiến thắng.' % (max(dm, dk), min(dm, dk), win_name)),
        ('Với kết quả trên, sự kiện ``%s thắng\'\' xảy ra' % lose_name,
         'Sai. Người thắng là %s với $%d$ viên bi đỏ (nhiều hơn $%d$).' % (win_name, max(dm, dk), min(dm, dk))),
    )
    p4 = (
        ('\\True Sự kiện ``Lấy được viên bi màu tím\'\' không bao giờ xảy ra trong thí nghiệm trên',
         'Đúng. Trong hộp không có viên bi nào màu tím.'),
        ('Vì trong hộp có $5$ bi xanh nhiều nhất nên ở lượt thứ $11$ chắc chắn sẽ bốc trúng bi xanh',
         'Sai. Dù bi xanh nhiều nhất nhưng vẫn có thể bốc phải bi đỏ hoặc bi vàng.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
