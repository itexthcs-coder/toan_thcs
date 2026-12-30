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


def bt_dang16_p4_b5_c8_hh6(self):
    # Real-world 1: Dong ho (Van dung 2 + Bai 8.27 SGK + TikZ)
    H = random.choice([7, 8])
    cnt = H - 3
    hr_ang = 90 - (H + 0.25) * 30
    ticks_str = ', '.join([str(k) for k in range(4, H + 1)])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.8);\n'
        '\\foreach \\k in {1,...,12} {\n'
        '  \\node at ({90-30*\\k}:1.45) {\\k};\n'
        '  \\draw[line width=1pt] ({90-30*\\k}:1.7)--({90-30*\\k}:1.8);\n'
        '}\n'
        '\\draw[line width=1pt, ->] (0,0)--(0:1.2);\n'
        '\\draw[line width=1pt, ->] (0,0)--(%s:0.85);\n'
        '\\fill (0,0) circle (1.8pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % str(hr_ang)
    noidungcauhoi = (
        'Quan sát mặt đồng hồ treo tường khi đồng hồ chỉ $%d$ giờ $15$ phút (như hình vẽ).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết đỉnh và hai cạnh của góc (nhỏ hơn góc bẹt) tạo bởi kim giờ và kim phút lúc $%d$ giờ $15$ phút, đồng thời liệt kê tất cả các vạch chỉ số trên mặt đồng hồ nằm trong góc đó.\n'
        '\\item Vào những thời điểm giờ đúng nào trong một ngày ($24$ giờ) thì kim giờ và kim phút trên đồng hồ tạo thành một góc bẹt? Giải thích.\n'
        '\\end{enumEX}'
    ) % (H, tikz, H)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Góc tạo bởi hai kim có đỉnh là tâm mặt đồng hồ và hai cạnh là hai tia chứa kim phút (chỉ vạch số $3$) và kim giờ (nằm giữa vạch số $%d$ và số $%d$).\\\\\n'
        'Các vạch chỉ số nằm trong góc đó gồm $%d$ vạch là: $%s$ (vạch số $3$ nằm trên cạnh chứa kim phút nên không tính là điểm trong).\n'
        '\\item Kim giờ và kim phút tạo thành góc bẹt khi hai tia chứa chúng là hai tia đối nhau (tức chỉ thẳng về hai hướng ngược nhau qua tâm đồng hồ).\\\\\n'
        'Vào các thời điểm giờ đúng (kim phút chỉ số $12$), kim giờ phải chỉ thẳng số $6$, nên đó là hai thời điểm: $6$ giờ (buổi sáng) và $18$ giờ (tức $6$ giờ chiều).\n'
        '\\end{enumEX}'
    ) % (H, H + 1, cnt, ticks_str)
    return _p4_wrap(noidungcauhoi, loigiai)
