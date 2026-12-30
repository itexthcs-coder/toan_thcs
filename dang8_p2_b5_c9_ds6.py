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

def bt_dang8_p2_b5_c9_ds6(self):
    noidungcauhoi = 'Tung đồng thời ba đồng xu cân đối phân biệt (thứ nhất, thứ hai, thứ ba) và ghi lại dãy mặt xuất hiện theo thứ tự ($S$: sấp, $N$: ngửa).'
    p1 = (
        ('\\True Có tất cả $8$ kết quả có thể xảy ra cho dãy mặt xuất hiện của ba đồng xu',
         'Đúng. Mỗi đồng xu có $2$ khả năng nên tổng số kết quả theo thứ tự là $2 \\cdot 2 \\cdot 2 = 8$.'),
        ('Có tất cả $6$ kết quả có thể xảy ra cho dãy mặt xuất hiện của ba đồng xu',
         'Sai. Số kết quả theo thứ tự là $2 \\cdot 2 \\cdot 2 = 8$, không phải $2 \\cdot 3 = 6$.'),
    )
    p2 = (
        ('\\True Có đúng $3$ kết quả mà trong đó xuất hiện đúng $1$ mặt Ngửa ($N$)',
         'Đúng. Gồm $(N; S; S), (S; N; S), (S; S; N)$ — đúng $3$ kết quả.'),
        ('Chỉ có $1$ kết quả duy nhất xuất hiện đúng $1$ mặt Ngửa ($N$)',
         'Sai. Mặt $N$ có thể rơi vào đồng xu thứ nhất, thứ hai hoặc thứ ba nên có $3$ kết quả.'),
    )
    p3 = (
        ('\\True Có $2$ kết quả mà cả ba đồng xu xuất hiện cùng một mặt',
         'Đúng. Đó là $(S; S; S)$ và $(N; N; N)$.'),
        ('Sự kiện ``Có ít nhất một đồng xu ra mặt Ngửa\'\' xảy ra với đúng $4$ kết quả có thể',
         'Sai. Chỉ có $(S; S; S)$ không có mặt $N$, nên có $8 - 1 = 7$ kết quả có ít nhất một mặt $N$.'),
    )
    p4 = (
        ('\\True Có $7$ kết quả có thể để sự kiện ``Có ít nhất một đồng xu ra mặt Sấp\'\' xảy ra',
         'Đúng. Trừ trường hợp $(N; N; N)$, còn $7$ kết quả đều có ít nhất một mặt $S$.'),
        ('Không thể xảy ra trường hợp cả ba đồng xu cùng ra mặt Sấp',
         'Sai. Kết quả $(S; S; S)$ hoàn toàn có thể xảy ra.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
