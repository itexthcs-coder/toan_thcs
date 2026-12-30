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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang5_p3_b5_c9_ds6(self):
    import itertools
    while True:
        n_coins = random.choice([4, 5])
        mode = random.choice([1, 2, 3])
        all_res = list(itertools.product(['S', 'N'], repeat=n_coins))
        if mode == 1:
            fav = [r for r in all_res if r[0] == 'S' and r.count('N') > r.count('S')]
            cond_txt = 'đồng xu thứ nhất ra mặt $S$ và số mặt $N$ thu được nhiều hơn số mặt $S$'
            exp_txt = 'Đồng xu đầu là $S$, trong $%d$ đồng xu còn lại số $N$ phải đủ lớn để tổng số $N$ vượt quá $%d$' % (n_coins - 1, n_coins // 2)
        elif mode == 2:
            k_n = 2 if n_coins == 4 else random.choice([2, 3])
            fav = [r for r in all_res if r[0] != r[1] and r.count('N') == k_n]
            cond_txt = 'hai đồng xu đầu ra hai mặt khác nhau và cả %d đồng xu có đúng $%d$ mặt $N$' % (n_coins, k_n)
            exp_txt = 'Hai đồng xu đầu là $(S; N)$ hoặc $(N; S)$ (đóng góp đúng $1$ mặt $N$), suy ra $%d$ đồng xu sau phải có đúng $%d$ mặt $N$' % (n_coins - 2, k_n - 1)
        else:
            fav = [r for r in all_res if r[0] == r[-1] and r.count('S') >= 2 and r.count('N') >= 1]
            cond_txt = 'đồng xu đầu và đồng xu cuối ra cùng mặt, đồng thời có ít nhất $2$ mặt $S$ và ít nhất $1$ mặt $N$'
            exp_txt = 'Đồng xu đầu và cuối cùng là $S$ hoặc cùng là $N$, kết hợp điều kiện có tối thiểu $2$ mặt $S$ và $1$ mặt $N$'
        ans = len(fav)
        if 2 <= ans <= 16:
            break
    fav_s = ', '.join('(%s)' % ';'.join(r) for r in fav)
    noidungcauhoi = (
        'Tung đồng thời $%d$ đồng xu cân đối phân biệt (theo thứ tự từ thứ nhất đến thứ $%d$) và ghi lại kết quả mặt xuất hiện ($S$: sấp, $N$: ngửa). '
        'Có bao nhiêu kết quả có thể xảy ra (theo thứ tự) để sự kiện “%s” xảy ra?'
    ) % (n_coins, n_coins, cond_txt)
    loigiai = (
        'Mỗi đồng xu có $2$ khả năng ($S$ hoặc $N$), nên không gian mẫu gồm $2^{%d} = %d$ bộ thứ tự.\\\\\n'
        '%s. Liệt kê các bộ thỏa mãn:\\\\\n'
        '%s.\\\\\n'
        'Vậy có $%d$ kết quả thuận lợi.'
    ) % (n_coins, len(all_res), exp_txt, fav_s, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
