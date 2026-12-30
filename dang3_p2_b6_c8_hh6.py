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


def bt_dang3_p2_b6_c8_hh6(self):
    deg_bad = random.choice([185, 195, 220, 270])
    noidungcauhoi = 'Xét các phát biểu về thước đo góc và số đo góc trong chương trình Toán 6:'
    p1 = (
        ('\\True Nửa hình tròn trên thước đo góc được chia thành $180$ phần bằng nhau, mỗi phần ứng với $1^\\circ$',
         'Đúng. Thước đo góc đơn giản chia nửa hình tròn thành $180$ phần bằng nhau, mỗi góc nhỏ đó là $1$ độ ($1^\\circ$).'),
        ('Nửa hình tròn trên thước đo góc được chia thành $360$ phần bằng nhau, mỗi phần ứng với $1^\\circ$',
         'Sai. Cả hình tròn mới tương ứng $360^\\circ$, còn thước đo góc là nửa hình tròn nên chia thành $180$ phần bằng nhau.'),
    )
    p2 = (
        ('\\True Mỗi góc có một số đo xác định và không vượt quá $180^\\circ$',
         'Đúng. Mỗi góc đều có một số đo và số đo của một góc không vượt quá $180^\\circ$.'),
        ('Có thể tồn tại một góc có số đo bằng $%d^\\circ$' % deg_bad,
         'Sai. Số đo của một góc không vượt quá $180^\\circ$, nên không có góc nào đo được $%d^\\circ$.' % deg_bad),
    )
    p3 = (
        ('\\True Khi hai tia chung gốc trùng nhau, hình ảnh thu được ứng với góc không có số đo $0^\\circ$',
         'Đúng. Theo phần Chú ý trong bài học, khi hai tia trùng nhau (như hai kim đồng hồ lúc $12$ giờ) ta có góc không ($0^\\circ$).'),
        ('Góc không có số đo bằng $90^\\circ$',
         'Sai. Góc vuông mới có số đo $90^\\circ$, còn góc không có số đo $0^\\circ$.'),
    )
    p4 = (
        ('\\True Để đo góc $xOy$, nếu tia $Ox$ đi qua vạch $0$ ở vòng cung nào thì đọc số đo tại tia $Oy$ trên chính vòng cung đó',
         'Đúng. Trên thước có hai vòng cung ghi số ngược chiều nhau, nên tia đầu tiên đi qua vạch $0$ ở vòng nào thì phải đọc kết quả ở đúng vòng đó.'),
        ('Khi đo góc $xOy$, chỉ cần đặt tâm thước trùng với $O$ và luôn đọc số đo ở vòng cung ngoài bất kể tia $Ox$ nằm bên nào',
         'Sai. Nếu tia $Ox$ đi qua vạch $0$ ở vòng cung trong thì phải đọc ở vòng cung trong; đọc nhầm vòng sẽ cho kết quả bù $180^\\circ - \\alpha$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
