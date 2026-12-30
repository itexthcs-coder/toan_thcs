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
def bt_dang13_p3_b5_c9_ds6(self):
    import itertools
    while True:
        cards = sorted(random.sample(range(4, 22), 6))
        combos = list(itertools.combinations(cards, 2))
        fav = [(u, v) for u, v in combos if math.gcd(u, v) == 1]
        ans = len(fav)
        if 4 <= ans <= 13:
            break
    sc = '; '.join(str(x) for x in cards)
    fav_s = ', '.join('(%d; %d)' % (u, v) for u, v in fav)
    noidungcauhoi = (
        'Một hộp gồm $6$ tấm thẻ giống nhau ghi các số $%s$. '
        'Lấy đồng thời ngẫu nhiên $2$ tấm thẻ từ hộp (không kể thứ tự). '
        'Có bao nhiêu kết quả thuận lợi cho sự kiện: “Hai số ghi trên hai thẻ nguyên tố cùng nhau (tức $\\text{ƯCLN}$ bằng $1$)”?'
    ) % sc
    loigiai = (
        'Tất cả các cặp $2$ thẻ có thể lấy (không kể thứ tự) gồm $\\dfrac{6 \\cdot 5}{2} = 15$ cặp.\\\\\n'
        'Các cặp hai số có $\\text{ƯCLN} = 1$ gồm: %s.\\\\\n'
        'Đếm được $%d$ kết quả thuận lợi.'
    ) % (fav_s, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
