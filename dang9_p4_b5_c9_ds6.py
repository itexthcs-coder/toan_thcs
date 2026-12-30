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
def bt_dang9_p4_b5_c9_ds6(self):
    import itertools
    while True:
        cards = sorted(random.sample(range(2, 14), 5))
        d = random.choice([3, 4])
        combos = list(itertools.combinations(cards, 2))
        e1 = [(u, v) for u, v in combos if (u + v) % 2 == 0]
        e2 = [(u, v) for u, v in combos if (u * v) % d == 0]
        both = [p for p in e1 if p in e2]
        if len(e1) >= 3 and len(e2) >= 3 and len(both) >= 1:
            break
    fmt = lambda seq: ', '.join('\\{%d; %d\\}' % p for p in seq)
    noidungcauhoi = (
        'Một hộp có $5$ tấm thẻ giống nhau ghi các số $%s$. Lấy đồng thời ngẫu nhiên $2$ tấm thẻ từ hộp (không kể thứ tự).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả $10$ kết quả có thể xảy ra (viết mỗi kết quả dưới dạng $\\{u; v\\}$).\n'
        '\\item Liệt kê các kết quả thuận lợi cho sự kiện $E_1$: “Tổng hai số trên hai thẻ là số chẵn” và sự kiện $E_2$: “Tích hai số trên hai thẻ chia hết cho $%d$”.\n'
        '\\item Tìm tất cả các kết quả làm cho cả hai sự kiện $E_1$ và $E_2$ cùng xảy ra.\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(x) for x in cards), d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tất cả $10$ kết quả có thể khi lấy đồng thời $2$ thẻ từ $5$ thẻ là:\\\\\n%s.\n'
        '\\item Xét từng cặp kết quả:\\\\\n'
        '- Tập kết quả thuận lợi cho $E_1$ (tổng chẵn, tức hai số cùng chẵn hoặc cùng lẻ): %s (gồm $%d$ kết quả).\\\\\n'
        '- Tập kết quả thuận lợi cho $E_2$ (tích chia hết cho $%d$): %s (gồm $%d$ kết quả).\n'
        '\\item Các kết quả để cả $E_1$ và $E_2$ cùng xảy ra (giao của hai tập trên) gồm: %s (có $%d$ kết quả).\n'
        '\\end{enumEX}'
    ) % (fmt(combos), fmt(e1), len(e1), d, fmt(e2), len(e2), fmt(both), len(both))
    return _p4_wrap(noidungcauhoi, loigiai)
