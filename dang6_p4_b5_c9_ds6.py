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
def bt_dang6_p4_b5_c9_ds6(self):
    import itertools
    all_res = list(itertools.product(['S', 'N'], repeat=3))
    k_target = random.choice([1, 2])
    target_name = 'Ngửa ($N$)' if k_target == 2 else 'Sấp ($S$)'
    ev1 = [r for r in all_res if r.count('N' if k_target == 2 else 'S') == 2]
    same_ends = random.choice([True, False])
    if same_ends:
        ev2 = [r for r in all_res if r[0] == r[2]]
        ev2_txt = "“Đồng xu thứ nhất và đồng xu thứ ba ra cùng mặt”"
    else:
        ev2 = [r for r in all_res if r[0] != r[2]]
        ev2_txt = "“Đồng xu thứ nhất và đồng xu thứ ba ra hai mặt khác nhau”"
    both = [r for r in ev1 if r in ev2]
    fmt = lambda seq: ', '.join('(%s; %s; %s)' % r for r in seq)
    noidungcauhoi = (
        'Tung đồng thời ba đồng xu cân đối phân biệt (thứ nhất, thứ hai, thứ ba) và ghi lại dãy mặt xuất hiện theo thứ tự ($S$: sấp, $N$: ngửa).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê có hệ thống tất cả $8$ kết quả có thể xảy ra.\n'
        '\\item Liệt kê các kết quả thuận lợi cho sự kiện $A$: “Có đúng $2$ đồng xu ra mặt %s” và sự kiện $B$: %s.\n'
        '\\item Tìm các kết quả để cả hai sự kiện $A$ và $B$ cùng xảy ra. Giải thích vì sao sự kiện “Số mặt Sấp bằng số mặt Ngửa trong $3$ đồng xu” là sự kiện không thể xảy ra.\n'
        '\\end{enumEX}'
    ) % (target_name, ev2_txt)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tất cả $8$ kết quả có thể xảy ra theo thứ tự (xu thứ nhất; xu thứ hai; xu thứ ba) là:\\\\\n%s.\n'
        '\\item Từ $8$ kết quả trên:\\\\\n'
        '- Các kết quả thuận lợi cho $A$ (đúng $2$ mặt %s) là: %s.\\\\\n'
        '- Các kết quả thuận lợi cho $B$ (%s) là: %s.\n'
        '\\item Giao của hai tập kết quả trên gồm: %s (có $%d$ kết quả).\\\\\n'
        'Vì tổng số đồng xu là $3$ (số lẻ) nên không thể chia đều thành hai phần nguyên bằng nhau ($3$ không chia hết cho $2$), do đó số mặt Sấp không bao giờ bằng số mặt Ngửa.\n'
        '\\end{enumEX}'
    ) % (
        fmt(all_res), target_name, fmt(ev1),
        ev2_txt.replace('“', '').replace('”', ''), fmt(ev2),
        fmt(both), len(both)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
