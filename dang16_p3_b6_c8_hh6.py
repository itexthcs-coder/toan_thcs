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


def bt_dang16_p3_b6_c8_hh6(self):
    # Hoi trong 1 ngay (24 gio), hoac chenh lech goc giua hai moc gio dung h1 va h2
    mode = random.choice(['diff_hr', 'sum_hr'])
    if mode == 'diff_hr':
        h1, h2 = random.choice([(1, 4), (2, 5), (1, 5), (2, 4), (3, 5)])
        d1, d2 = 30 * h1, 30 * h2
        ans = d2 - d1
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) circle (1.7);\n'
            '\\foreach \\k in {1,...,12} {\n'
            '  \\draw[line width=1pt] ({90-30*\\k}:1.56)--({90-30*\\k}:1.7);\n'
            '  \\node at ({90-30*\\k}:1.34) {$\\k$};\n'
            '}\n'
            '\\fill (0,0) circle (1pt);\n'
            '\\draw[line width=1pt, ->] (0,0)--(90:1.12);\n'
            '\\draw[line width=1pt, ->] (0,0)--(%d:0.82);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (90 - d2)
        noidungcauhoi = ('Mặt đồng hồ hình tròn được chia đều thành $12$ khoảng giờ (mỗi khoảng ứng với góc $30^\\circ$). Hỏi góc tạo bởi kim giờ và kim phút lúc $%d$ giờ đúng lớn hơn góc tạo bởi hai kim lúc $%d$ giờ đúng bao nhiêu độ (hình bên minh họa đồng hồ lúc $%d$ giờ đúng)?\\\\\n%s' % (h2, h1, h2, tikz))
        kq_str = str(ans)
        loigiai = ('Lúc $%d$ giờ đúng, góc giữa hai kim là $%d \\cdot 30^\\circ = %d^\\circ$.\\\\\nLúc $%d$ giờ đúng, góc giữa hai kim là $%d \\cdot 30^\\circ = %d^\\circ$.\\\\\nHiệu số đo là: $%d^\\circ - %d^\\circ = %d^\\circ$. Vậy đáp án là $%d$.' % (h2, h2, d2, h1, h1, d1, d2, d1, ans, ans))
    else:
        # Tong so thoi diem gio dung trong 1 ngay (24 gio: 0..23) tao goc vuong (3, 9, 15, 21 -> 4) hoac goc nhon (1, 2, 10, 11, 13, 14, 22, 23 -> 8) hoac goc tu (4, 5, 7, 8, 16, 17, 19, 20 -> 8)
        ask, ans, list_h = random.choice([
            ('góc vuông ($90^\\circ$)', 4, '3 giờ, 9 giờ, 15 giờ và 21 giờ'),
            ('góc nhọn', 8, '1 giờ, 2 giờ, 10 giờ, 11 giờ, 13 giờ, 14 giờ, 22 giờ và 23 giờ'),
            ('góc tù', 8, '4 giờ, 5 giờ, 7 giờ, 8 giờ, 16 giờ, 17 giờ, 19 giờ và 20 giờ'),
            ('góc bẹt ($180^\\circ$)', 2, '6 giờ và 18 giờ'),
        ])
        noidungcauhoi = ('Xét các thời điểm \\textbf{giờ đúng} trong một ngày (từ $0$ giờ đến $23$ giờ, gồm $24$ thời điểm giờ đúng). Có tất cả bao nhiêu thời điểm mà kim giờ và kim phút trên đồng hồ tạo với nhau thành %s?' % ask)
        kq_str = str(ans)
        loigiai = ('Trong một ngày $24$ giờ (hai vòng quay của kim giờ), các thời điểm giờ đúng mà hai kim tạo thành %s là: %s.\\\\\nVậy có tất cả $%d$ thời điểm thỏa mãn.' % (ask, list_h, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
