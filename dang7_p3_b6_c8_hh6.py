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


def bt_dang7_p3_b6_c8_hh6(self):
    # n tia tao (n-1) khoang lien tiep bang nhau, moi khoang d do, tong (n-1)*d < 180
    configs = [
        (5, 30), # 4*30=120: 30(4), 60(3), 90(2), 120(1) -> nhon=7, vuong=2, tu=1
        (5, 35), # 4*35=140: 35(4), 70(3), 105(2), 140(1) -> nhon=7, tu=3
        (6, 25), # 5*25=125: 25(5), 50(4), 75(3), 100(2), 125(1) -> nhon=12, tu=3
        (6, 30), # 5*30=150: 30(5), 60(4), 90(3), 120(2), 150(1) -> nhon=9, vuong=3, tu=3
        (7, 25), # 6*25=150: 25(6), 50(5), 75(4), 100(3), 125(2), 150(1) -> nhon=15, tu=6
    ]
    n, d = random.choice(configs)
    ask = random.choice(['nhọn', 'tù'])
    cnt = 0
    details = []
    for k in range(1, n):
        deg = k * d
        c_k = n - k
        if (ask == 'nhọn' and 0 < deg < 90) or (ask == 'tù' and 90 < deg < 180):
            cnt += c_k
            details.append('$%d$ góc bằng $%d^\\circ$' % (c_k, deg))
    kq_str = str(cnt)
    v = random.choice(['O', 'M', 'A'])
    noidungcauhoi = ('Cho $%d$ tia chung gốc $%s$ xếp theo thứ tự sao cho hai tia kề nhau bất kì tạo với nhau góc $%d^\\circ$ (góc lớn nhất tạo bởi hai tia ngoài cùng bằng $%d^\\circ$). Hỏi trong tất cả các góc có đỉnh $%s$ tạo bởi hai tia bất kì trong $%d$ tia đó, có bao nhiêu góc %s?' % (n, v, d, (n - 1) * d, v, n, ask))
    loigiai = ('Từ $%d$ tia đã cho, các góc tạo thành có số đo là bội của $%d^\\circ$ từ $%d^\\circ$ đến $%d^\\circ$. Cụ thể, góc bằng $k \\cdot %d^\\circ$ có đúng $%d - k$ góc.\\\\\nCác góc %s (%s) gồm: %s.\\\\\nVậy tổng số góc %s là: $%d$.' % (n, d, d, (n - 1) * d, d, n, ask, 'nhỏ hơn $90^\\circ$' if ask == 'nhọn' else 'lớn hơn $90^\\circ$ và nhỏ hơn $180^\\circ$', '; '.join(details), ask, cnt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
