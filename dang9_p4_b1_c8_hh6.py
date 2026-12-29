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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang9_p4_b1_c8_hh6(self):
    labels = random.sample(['a', 'b', 'c', 'd', 'e', 'm', 'n', 'p'], 5)
    la, lb, lc, ld, le = labels
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
        '\\draw[line width=1pt] (0,0.8)--(4.8,3.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0,0)--(4.8,2.4) node[below right] {$%s$};\n'
        '\\draw[line width=1pt] (0,3.2)--(3.2,0) node[below] {$%s$};\n'
        '\\draw[line width=1pt] (1.6,3.2)--(4.8,0) node[below] {$%s$};\n'
        '\\draw[line width=1pt] (0,2.4)--(4.8,2.4) node[right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, ld, le)
    noidungcauhoi = (
        'Quan sát $5$ đường thẳng $%s, %s, %s, %s, %s$ được vẽ trên lưới ô vuông dưới đây.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra tất cả các cặp đường thẳng song song với nhau và giải thích dựa vào lưới ô vuông.\n'
        '\\item Có tất cả bao nhiêu giao điểm tạo thành bởi $5$ đường thẳng đã cho (kể cả trên viền lưới)? Giải thích cách đếm.\n'
        '\\end{enumEX}'
    ) % (la, lb, lc, ld, le, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quan sát lưới ô vuông, ta tìm được $2$ cặp đường thẳng song song là:\\\\\n'
        '- $%s // %s$: Cả hai đường thẳng đều đi ngang qua $2$ ô vuông rồi lên $1$ ô vuông nên chúng luôn cách đều nhau và không cắt nhau.\\\\\n'
        '- $%s // %s$: Cả hai đường thẳng đều đi chéo qua từng đỉnh ô vuông (sang phải $1$ ô vuông, xuống $1$ ô vuông) nên chúng song song với nhau.\\\\\n'
        'Đường thẳng $%s$ nằm ngang nên cắt cả bốn đường thẳng $%s, %s, %s, %s$.\n'
        '\\item Trong $\\dfrac{5 \\cdot 4}{2} = 10$ cặp đường thẳng, có $2$ cặp song song là $(%s, %s)$ và $(%s, %s)$ không cắt nhau, còn lại $8$ cặp đường thẳng đều cắt nhau tại các điểm phân biệt (không có ba đường thẳng nào đồng quy).\\\\\n'
        'Cụ thể: cặp $(%s, %s)$ đều cắt cặp $(%s, %s)$ tạo thành $2 \\cdot 2 = 4$ giao điểm; đường thẳng $%s$ cắt cả $%s, %s, %s, %s$ tại $4$ giao điểm khác.\\\\\n'
        'Vậy tổng cộng có $4 + 4 = 8$ (giao điểm).\n'
        '\\end{enumEX}'
    ) % (la, lb, lc, ld, le, la, lb, lc, ld, la, lb, lc, ld, la, lb, lc, ld, le, la, lb, lc, ld)
    return _p4_wrap(noidungcauhoi, loigiai)
