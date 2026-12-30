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


def bt_dang20_p4_b6_c8_hh6(self):
    a1 = random.choice([30, 35, 40])
    a2 = random.choice([65, 75, 80])
    ang_2 = a1 + a2
    rem = 180 - ang_2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (-2.6,0)--(2.6,0);\n'
        '\\draw[line width=1pt, ->] (O)--(2.1,1.3) node[above right] {$A$};\n'
        '\\draw[line width=1pt, dashed, ->] (O)--(-1.1,2.1) node[above left] {$B$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\node[right] at (2.6,0) {$x$};\n'
        '\\node[left] at (-2.6,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một cánh tay cần cẩu đặt trên bệ quay tại điểm $O$ ban đầu nằm xuôi theo tia $Ox$ của đường thẳng ngang $xy$ (như hình vẽ). Giai đoạn $1$, cần cẩu nâng lên một góc $\\widehat{xOA} = %d^\\circ$; giai đoạn $2$, cần cẩu tiếp tục quay cùng chiều thêm $%d^\\circ$ nữa tới vị trí tia $OB$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc $\\widehat{xOB}$ và cho biết mỗi góc $\\widehat{xOA}$, $\\widehat{xOB}$ thuộc loại góc nào.\n'
        '\\item Cần cẩu cần quay cùng chiều thêm một góc $\\widehat{BOy}$ bằng bao nhiêu độ nữa để hạ sát về phía đối diện theo tia $Oy$ (khi đó hai tia $Ox, Oy$ tạo thành góc gì)? So sánh độ lớn của $\\widehat{xOB}$ với $\\widehat{BOy}$.\n'
        '\\end{enumEX}'
    ) % (a1, a2, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đo góc $\\widehat{xOB}$ là: $%d^\\circ + %d^\\circ = %d^\\circ$.\\\\\n'
        'Vì $\\widehat{xOA} = %d^\\circ < 90^\\circ$ nên $\\widehat{xOA}$ là góc nhọn; vì $90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{xOB}$ là góc tù.\n'
        '\\item Để cần cẩu hạ về tia $Oy$ (hai tia $Ox, Oy$ đối nhau tạo thành góc bẹt $180^\\circ$), cần cẩu cần quay tiếp một góc là: $\\widehat{BOy} = 180^\\circ - %d^\\circ = %d^\\circ$ (góc nhọn).\\\\\n'
        'Vì $%d^\\circ > %d^\\circ$ nên $\\widehat{xOB} > \\widehat{BOy}$.\n'
        '\\end{enumEX}'
    ) % (a1, a2, ang_2, a1, ang_2, ang_2, rem, ang_2, rem)
    return _p4_wrap(noidungcauhoi, loigiai)
