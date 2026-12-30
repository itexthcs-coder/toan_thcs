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


def bt_dang17_p4_b4_c8_hh6(self):
    # Real-world 2: Do diem chinh giua cay gay bang 2 cach (Bai 8.18 SGK tr.56 + gap soi day)
    q = random.choice([30, 35, 40, 45])
    L_stick = 4 * q
    half_stick = 2 * q
    extra = random.choice([12, 16, 20])
    L_rope = L_stick + extra
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (N) at (1.5,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (B) at (6.0,0);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (N) circle (1.2pt) node[above] {$N$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Bạn Nam có một cây gậy gỗ thẳng $AB$ dài $%d\\text{ cm}$ và một sợi dây mềm thẳng dài $%d\\text{ cm}$ (hình vẽ).\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu hai cách giúp bạn Nam tìm được điểm chính giữa $M$ của cây gậy $AB$ (trường hợp dùng thước đo độ dài và trường hợp chỉ dùng sợi dây).\n'
        '\\item Sau khi cắt bỏ phần dây thừa dài $%d\\text{ cm}$ để sợi dây vừa bằng chiều dài cây gậy, bạn Nam gập đôi sợi dây đánh dấu trung điểm $M$, rồi gập đôi nửa đoạn $AM$ để đánh dấu điểm $N$. Hãy tính độ dài các đoạn thẳng $AN$, $NM$ và $NB$.\n'
        '\\end{enumEX}'
    ) % (L_stick, L_rope, tikz, extra)
    nb = L_stick - q
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai cách tìm điểm chính giữa $M$ của cây gậy $AB$:\\\n'
        '- Cách 1 (dùng thước đo độ dài): Đo độ dài cây gậy được $%d\\text{ cm}$, rồi đo từ một đầu $A$ một đoạn dài $\\dfrac{%d}{2} = %d\\text{ cm}$ để đánh dấu điểm $M$.\\\n'
        '- Cách 2 (chỉ dùng sợi dây): Áp sợi dây dọc theo cây gậy và cắt bỏ đoạn dây thừa để độ dài dây bằng đúng cây gậy $AB$; sau đó gập đôi sợi dây cho hai đầu trùng nhau để lấy nếp gấp chính giữa, rồi ướm lại vào cây gậy để đánh dấu điểm $M$.\n'
        '\\item Sau khi cắt bỏ đoạn thừa $%d\\text{ cm}$, phần dây còn lại dài: $%d - %d = %d\\text{ (cm)}$ (bằng đúng $AB$).\\\n'
        'Vì $M$ là trung điểm $AB$ nên $AM = MB = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Vì $N$ là trung điểm của đoạn $AM$ nên $AN = NM = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Vì $M$ nằm giữa $N$ và $B$ nên $NB = NM + MB = %d + %d = %d\\text{ (cm)}$ (hoặc $NB = AB - AN = %d - %d = %d\\text{ cm}$).\n'
        '\\end{enumEX}' % (L_stick, L_stick, half_stick, extra, L_rope, extra, L_stick, L_stick, half_stick, half_stick, q, q, half_stick, nb, L_stick, q, nb)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
