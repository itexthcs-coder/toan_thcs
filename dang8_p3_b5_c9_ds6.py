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
def bt_dang8_p3_b5_c9_ds6(self):
    import itertools
    while True:
        n_cards = random.choice([5, 6])
        cards = sorted(random.sample(range(2, 16), n_cards))
        d = random.choice([3, 4, 5])
        combos = list(itertools.combinations(cards, 2))
        M = len(combos)
        fav = [(u, v) for u, v in combos if (u + v) % d == 0]
        K = len(fav)
        ans = M - K
        if 2 <= K <= M - 3:
            break
    sc = '; '.join(str(x) for x in cards)
    fav_s = ', '.join('(%d; %d)' % (u, v) for u, v in fav)
    noidungcauhoi = (
        'Một hộp có $%d$ tấm thẻ ghi các số $%s$. Lấy đồng thời ngẫu nhiên $2$ tấm thẻ từ hộp (không kể thứ tự). '
        'Gọi $M$ là tổng số kết quả có thể xảy ra và $K$ là số kết quả thuận lợi cho sự kiện “Tổng hai số trên hai thẻ chia hết cho $%d$”. '
        'Có bao nhiêu kết quả để sự kiện trên không xảy ra (tức tính $M - K$)?'
    ) % (n_cards, sc, d)
    loigiai = (
        'Số cách chọn $2$ thẻ từ $%d$ thẻ không kể thứ tự là $M = \\dfrac{%d \\cdot %d}{2} = %d$ (kết quả).\\\\\n'
        'Các cặp hai thẻ có tổng chia hết cho $%d$ gồm: %s (có $K = %d$ cặp).\\\\\n'
        'Vậy số kết quả để sự kiện trên không xảy ra là $M - K = %d - %d = %d$.'
    ) % (n_cards, n_cards, n_cards - 1, M, d, fav_s, K, M, K, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
