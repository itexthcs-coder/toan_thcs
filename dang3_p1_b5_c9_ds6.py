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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang3_p1_b5_c9_ds6(self):
    a = random.randint(2, 6)
    vals = [a, a + 2, a + 4, a + 6]
    s_txt = '; '.join(str(v) for v in vals)
    mode = random.choice(['pick', 'dice', 'coin'])
    if mode == 'pick':
        noidungcauhoi = 'Chọn ngẫu nhiên một số từ tập hợp $A = \\{%s\\}$. Tập hợp tất cả các kết quả có thể của thí nghiệm này là gì?' % s_txt
        da = '$\\{%s\\}$' % s_txt
        ds = [
            '$\\{%d; %d\\}$' % (vals[0], vals[-1]),
            '$\\{%d\\}$' % len(vals),
            '$\\{%s\\}$' % ('; '.join(str(v + 1) for v in vals)),
        ]
        lg = 'Khi chọn ngẫu nhiên một phần tử từ tập $A$, mỗi phần tử của $A$ đều có thể được chọn nên tập kết quả có thể là $\\{%s\\}$.' % s_txt
    elif mode == 'dice':
        noidungcauhoi = 'Gieo một con xúc xắc cân đối $6$ mặt và quan sát số chấm ở mặt trên cùng. Tập hợp tất cả các kết quả có thể xảy ra là gì?'
        da = '$\\{1; 2; 3; 4; 5; 6\\}$'
        ds = [
            '$\\{1; 2; 3; 4; 5\\}$',
            '$\\{2; 4; 6\\}$',
            '$\\{0; 1; 2; 3; 4; 5; 6\\}$',
        ]
        lg = 'Con xúc xắc có $6$ mặt có số chấm từ $1$ đến $6$ nên tập các kết quả có thể là $\\{1; 2; 3; 4; 5; 6\\}$.'
    else:
        noidungcauhoi = 'Tung một đồng xu cân đối gồm hai mặt Sấp ($S$) và Ngửa ($N$). Có bao nhiêu kết quả có thể xảy ra về mặt xuất hiện của đồng xu?'
        da = '$2$ kết quả'
        ds = ['$1$ kết quả', '$3$ kết quả', '$4$ kết quả']
        lg = 'Mặt xuất hiện của đồng xu có thể là Sấp ($S$) hoặc Ngửa ($N$), gồm $2$ kết quả có thể.'
    return _p1_wrap(noidungcauhoi, da, ds, lg)
