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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang15_p4_b6_c8_hh6(self):
    k = random.choice([2, 3, 4])
    # Goi so do goc nhon la alpha (0 < alpha < 90). Muon k*alpha la goc tu thi 90 < k*alpha < 180 => 90/k < alpha < 180/k.
    # Tim min va max nguyen duong cua alpha thoa man!
    cands = [x for x in range(1, 90) if 90 < k * x < 180]
    min_x, max_x = cands[0], cands[-1]
    noidungcauhoi = (
        'Gọi $x^\\circ$ ($x$ là số tự nhiên) là số đo của một góc nhọn sao cho khi nhân số đo góc đó lên $%d$ lần thì ta thu được một góc tù.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị nhỏ nhất và giá trị lớn nhất có thể của số tự nhiên $x$, và cho biết có tất cả bao nhiêu giá trị $x$ thỏa mãn.\n'
        '\\item Bạn An nhận xét rằng với $x = 45$ thì cũng tạo thành góc tù hoặc góc hợp lệ nếu nhân với $%d$. Nhận xét của bạn An đúng hay sai? Giải thích rõ.\n'
        '\\end{enumEX}'
    ) % (k, k)
    cnt = len(cands)
    val_45 = k * 45
    reason_45 = 'bằng $90^\\circ$ nên là góc vuông (không phải góc tù)' if val_45 == 90 else ('bằng $%d^\\circ > 180^\\circ$ vượt quá giới hạn $180^\\circ$ của một góc' % val_45 if val_45 > 180 else 'bằng $180^\\circ$ (góc bẹt, không phải góc tù)')
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì góc ban đầu là góc nhọn nên $0 < x < 90$.\\\\\n'
        'Góc mới có số đo $(%dx)^\\circ$ là góc tù nên $90 < %dx < 180$.\\\\\n'
        '- Với $k = %d$, ta cần %s, suy ra số tự nhiên $x$ nhỏ nhất là $%d$ và lớn nhất là $%d$.\\\\\n'
        '- Số các giá trị tự nhiên $x$ thỏa mãn là: $%d - %d + 1 = %d$ (giá trị).\n'
        '\\item Với $x = 45$, khi nhân $%d$ ta được $%d \\cdot 45^\\circ = %d^\\circ$, giá trị này %s. Vậy nhận xét của bạn An là sai.\n'
        '\\end{enumEX}'
    ) % (k, k, k, ('$\\dfrac{90}{%d} < x < \\dfrac{180}{%d}$' % (k, k)), min_x, max_x, max_x, min_x, cnt, k, k, val_45, reason_45)
    return _p4_wrap(noidungcauhoi, loigiai)
