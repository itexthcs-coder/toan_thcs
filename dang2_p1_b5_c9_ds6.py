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

def bt_dang2_p1_b5_c9_ds6(self):
    n_rolls = random.choice([6, 7, 8])
    subset = sorted(random.sample([1, 2, 3, 4, 5, 6], 4))
    seq = [random.choice(subset) for _ in range(n_rolls)]
    while len(set(seq)) < 3:
        seq = [random.choice(subset) for _ in range(n_rolls)]
    real_sub = sorted(set(seq))
    sub_str = '; '.join(str(z) for z in real_sub)
    seq_str = '; '.join(str(z) for z in seq)
    noidungcauhoi = (
        'Thực hiện gieo một con xúc xắc cân đối $6$ mặt liên tiếp $%d$ lần, thu được số chấm xuất hiện lần lượt là: $%s$. '
        'Từ kết quả đó, bạn $A$ kết luận tập hợp tất cả các kết quả có thể của thí nghiệm gieo xúc xắc là $S = \\{%s\\}$. Kết luận của bạn $A$ đúng hay sai? Vì sao?'
    ) % (n_rolls, seq_str, sub_str)
    da = 'Sai, vì tập hợp tất cả các kết quả có thể khi gieo xúc xắc là $\\{1; 2; 3; 4; 5; 6\\}$ dù một số mặt chưa xuất hiện trong $%d$ lần gieo đó' % n_rolls
    ds = [
        'Đúng, vì qua $%d$ lần gieo chỉ thấy xuất hiện các mặt thuộc tập $\\{%s\\}$' % (n_rolls, sub_str),
        'Sai, vì số kết quả có thể phải tính bằng tổng $%d$ lần gieo nên phải có đủ $%d$ phần tử phân biệt' % (n_rolls, n_rolls),
        'Đúng, vì những mặt chưa xuất hiện trong $%d$ lần đầu thì không bao giờ xuất hiện được nữa' % n_rolls,
    ]
    loigiai = 'Con xúc xắc có $6$ mặt ghi từ $1$ đến $6$ chấm nên tập tất cả các kết quả có thể luôn là $\\{1; 2; 3; 4; 5; 6\\}$. Việc chỉ gặp $\\{%s\\}$ trong $%d$ lần thử chỉ là kết quả ngẫu nhiên của mẫu thử hữu hạn đó.' % (sub_str, n_rolls)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
