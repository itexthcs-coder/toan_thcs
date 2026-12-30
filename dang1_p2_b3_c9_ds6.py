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


def bt_dang1_p2_b3_c9_ds6(self):
    noidungcauhoi = 'Xét tính đúng sai của các khẳng định sau về cách vẽ và đọc biểu đồ cột:'
    p1 = (
        ('\\True Trên biểu đồ cột chuẩn, các hình chữ nhật biểu diễn các đối tượng phải có chiều rộng bằng nhau',
         'Đúng. Theo quy tắc vẽ biểu đồ cột, chiều rộng các cột bằng nhau còn chiều cao biểu thị số liệu.'),
        ('Trên biểu đồ cột, cột nào có số liệu lớn hơn thì phải vẽ rộng hơn để dễ nhận biết',
         'Sai. Các cột phải có chiều rộng bằng nhau; sự khác biệt số liệu chỉ thể hiện qua chiều cao cột.'),
    )
    p2 = (
        ('\\True Trong một số biểu đồ cột có các số liệu đều lớn và gần nhau, khoảng cách từ gốc $0$ đến vạch chia đầu tiên có thể không tỉ lệ bằng các bước chia tiếp theo',
         'Đúng. Theo chú ý trong bài học, khoảng cách từ gốc $0$ đến vạch đầu tiên (ví dụ $20$ hay $100$) có thể thu gọn để biểu đồ cân đối hơn.'),
        ('Trên trục đứng của mọi biểu đồ cột, khoảng cách từ gốc $0$ đến vạch đầu tiên bắt buộc luôn phải giữ nguyên tỉ lệ với các bước chia sau dù số liệu rất lớn',
         'Sai. Có thể thu gọn khoảng cách từ gốc $0$ đến vạch chia đầu tiên để làm rõ phần chênh lệch giữa các số liệu lớn.'),
    )
    p3 = (
        ('\\True Khi bảng thống kê có số liệu âm, biểu đồ cột vẫn hợp lí với các cột âm hướng xuống dưới trục ngang',
         'Đúng. Giá trị dương hướng lên trên trục ngang, giá trị âm hướng xuống dưới trục ngang.'),
        ('Biểu đồ cột hoàn toàn không thể biểu diễn được bảng thống kê có chứa số âm',
         'Sai. Các cột mang giá trị âm được vẽ hướng xuống dưới trục ngang.'),
    )
    p4 = (
        ('\\True Nếu một đối tượng có số liệu bằng $0$ thì vị trí cột tương ứng có chiều cao bằng $0$ (không có cột nhô lên)',
         'Đúng. Chiều cao bằng $0$ ứng với số liệu $0$.'),
        ('Biểu đồ thanh ngang và biểu đồ cột thẳng đứng không thể biểu diễn cùng một bảng số liệu',
         'Sai. Cả hai đều biểu diễn được cùng một bảng thống kê, chỉ đổi vai trò hai trục.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
