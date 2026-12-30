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


def bt_dang19_p4_b6_c8_hh6(self):
    k = random.choice([3, 4, 7])
    base = 180 // (k + 2)
    top = k * base
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (A) at (2.1,1.3);\n'
        '\\coordinate (H) at (2.1,0);\n'
        '\\draw[line width=1pt] (B)--(A)--(C);\n'
        '\\draw[line width=1pt, dashed] (B)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(H);\n'
        '\\draw[line width=1pt] (2.1,0.26)--(2.36,0.26)--(2.36,0);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Khi thiết kế phần mái nhà hình chữ $A$ (tam giác $ABC$ cân đối như hình vẽ, $H$ nằm giữa $B$ và $C$ với thanh chống thẳng đứng $AH$ vuông góc $BC$), người kĩ sư yêu cầu hai góc dốc bằng nhau ($\\widehat{ABC} = \\widehat{ACB}$), góc đỉnh nóc $\\widehat{BAC}$ gấp $%d$ lần góc dốc $\\widehat{ABC}$ và biết tổng ba góc của tam giác bằng $180^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc dốc $\\widehat{ABC}$ và góc đỉnh nóc $\\widehat{BAC}$, sau đó phân loại các góc của tam giác $ABC$.\n'
        '\\item Kể tên tất cả các góc vuông và góc bẹt tại vị trí chân thanh chống $H$.\n'
        '\\end{enumEX}'
    ) % (k, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{ABC} = \\widehat{ACB}$ và $\\widehat{BAC} = %d \\cdot \\widehat{ABC}$ nên tổng ba góc ứng với $%d + 1 + 1 = %d$ lần góc $\\widehat{ABC}$.\\\\\n'
        'Suy ra góc dốc $\\widehat{ABC} = \\widehat{ACB} = 180^\\circ : %d = %d^\\circ$ (là các góc nhọn).\\\\\n'
        'Góc đỉnh nóc $\\widehat{BAC} = %d \\cdot %d^\\circ = %d^\\circ$ (vì $90^\\circ < %d^\\circ < 180^\\circ$ nên là góc tù).\n'
        '\\item Tại điểm $H$ trên thanh ngang $BC$:\\\\\n'
        '- Có $2$ góc vuông là $\\widehat{AHB}$ và $\\widehat{AHC}$ (cùng bằng $90^\\circ$);\\\\\n'
        '- Có $1$ góc bẹt là $\\widehat{BHC}$ (bằng $180^\\circ$).\n'
        '\\end{enumEX}'
    ) % (k, k, k + 2, k + 2, base, k, base, top, top)
    return _p4_wrap(noidungcauhoi, loigiai)
