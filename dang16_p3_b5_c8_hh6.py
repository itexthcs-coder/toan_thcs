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


def bt_dang16_p3_b5_c8_hh6(self):
    # Real-world 1: Dong ho (Van dung 2 + Bai 8.27 SGK)
    mode = random.choice(['15', '00'])
    if mode == '15':
        H = random.choice([7, 8])
        cnt = H - 3
        hr_ang = 90 - (H + 0.25) * 30
        min_ang = 0
        time_str = '$%d$ giờ $15$ phút' % H
        ticks_str = ', '.join([str(k) for k in range(4, H + 1)])
        lg = 'Lúc %s, kim phút chỉ đúng vạch số $3$ còn kim giờ nằm giữa hai vạch số $%d$ và $%d$.\\\\\nCác vạch chỉ số nằm bên trong góc nhỏ hơn tạo bởi kim giờ và kim phút là các số: $%s$ (không tính vạch số $3$ vì nằm trên cạnh chứa kim phút).\\\\\nVậy có tất cả $%d$ vạch chỉ số.' % (time_str, H, H + 1, ticks_str, cnt)
    else:
        H = random.choice([3, 4, 5, 8, 9])
        if H <= 5:
            cnt = H - 1
            ticks_str = ', '.join([str(k) for k in range(1, H)])
        else:
            cnt = 12 - H - 1
            ticks_str = ', '.join([str(k) for k in range(H + 1, 12)])
        hr_ang = 90 - H * 30
        min_ang = 90
        time_str = '$%d$ giờ đúng' % H
        lg = 'Lúc %s, kim phút chỉ đúng vạch số $12$ và kim giờ chỉ đúng vạch số $%d$.\\\\\nCác vạch chỉ số nằm bên trong góc nhỏ hơn tạo bởi hai kim là: $%s$ (không tính hai vạch $12$ và $%d$ nằm trên hai cạnh).\\\\\nVậy có tất cả $%d$ vạch chỉ số.' % (time_str, H, ticks_str, H, cnt)
    kq_str = str(cnt)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.8);\n'
        '\\foreach \\k in {1,...,12} {\n'
        '  \\node at ({90-30*\\k}:1.45) {\\k};\n'
        '  \\draw[line width=1pt] ({90-30*\\k}:1.7)--({90-30*\\k}:1.8);\n'
        '}\n'
        '\\draw[line width=1pt, ->] (0,0)--(%s:1.2);\n'
        '\\draw[line width=1pt, ->] (0,0)--(%s:0.85);\n'
        '\\fill (0,0) circle (1.8pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(min_ang), str(hr_ang))
    noidungcauhoi = ('Quan sát mặt đồng hồ treo tường khi đồng hồ chỉ %s (như hình vẽ).\\\\\n%sTrong $12$ vạch chỉ số từ $1$ đến $12$ trên mặt đồng hồ, có bao nhiêu vạch nằm trong góc (không phải góc bẹt) tạo bởi kim giờ và kim phút tại thời điểm đó?' % (time_str, tikz))
    return _p3_wrap(noidungcauhoi, kq_str, lg)
