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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang16_p3_b2_c8_hh6(self):
    n = random.choice([3, 4, 5, 6, 7])
    m = random.choice([3, 4, 5, 6])
    per_ray = int(sp.binomial(m + 1, 3))
    ans = n * per_ray
    kq_str = str(ans)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,1.4);\n'
        '\\draw[line width=1pt] (H)--(5.4,2.5);\n'
        '\\draw[line width=1pt] (H)--(5.4,1.4);\n'
        '\\draw[line width=1pt] (H)--(5.4,0.3);\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\fill (1.8,1.77) circle (1pt);\n'
        '\\fill (3.3,2.07) circle (1pt);\n'
        '\\fill (4.7,2.36) circle (1pt);\n'
        '\\fill (1.8,1.4) circle (1pt);\n'
        '\\fill (3.3,1.4) circle (1pt);\n'
        '\\fill (4.7,1.4) circle (1pt);\n'
        '\\fill (1.8,1.03) circle (1pt);\n'
        '\\fill (3.3,0.73) circle (1pt);\n'
        '\\fill (4.7,0.44) circle (1pt);\n'
        '\\node[right] at (5.4,2.5) {Tia 1};\n'
        '\\node[right] at (5.4,1.4) {Tia 2};\n'
        '\\node[right] at (5.4,0.3) {Tia ...};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một ngọn hải đăng đặt tại vị trí $H$ quét $%d$ tia sáng phân biệt ra mặt biển (hình vẽ minh họa các tia sáng và các phao tiêu). '
        'Trên mỗi tia sáng đó người ta neo đúng $%d$ phao tiêu dẫn đường (đều khác $H$, không có ba điểm nào thẳng hàng ngoài các điểm nằm trên cùng một tia sáng gốc $H$). '
        'Hỏi trong các vị trí gồm ngọn hải đăng $H$ và toàn bộ phao tiêu trên $%d$ tia sáng đó, có tất cả bao nhiêu bộ ba điểm thẳng hàng (không phân biệt thứ tự)?\\\\\n%s'
    ) % (n, m, n, tikz)
    loigiai = (
        'Trên mỗi tia sáng xuất phát từ ngọn hải đăng $H$ có $1$ điểm gốc $H$ và $%d$ phao tiêu, tức là có $%d + 1 = %d$ điểm thẳng hàng.\\\\\n'
        'Số bộ ba điểm thẳng hàng trên mỗi tia sáng là: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).\\\\\n'
        'Vì ngoài các điểm nằm trên cùng một tia sáng gốc $H$ thì không có ba điểm nào khác thẳng hàng, nên tổng số bộ ba điểm thẳng hàng trên cả $%d$ tia sáng là: $%d \\cdot %d = %d$ (bộ ba).'
    ) % (m, m, m + 1, m + 1, m, m - 1, per_ray, n, n, per_ray, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
