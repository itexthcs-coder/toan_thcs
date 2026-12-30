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


def bt_dang16_p4_b6_c8_hh6(self):
    hr1 = random.choice([1, 2])
    hr2 = random.choice([4, 5])
    d1, d2 = 30 * hr1, 30 * hr2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.8);\n'
        '\\foreach \\k in {1,...,12} {\n'
        '  \\draw[line width=1pt] ({90-30*\\k}:1.65)--({90-30*\\k}:1.8);\n'
        '  \\node at ({90-30*\\k}:1.42) {$\\k$};\n'
        '}\n'
        '\\fill (0,0) circle (1pt);\n'
        '\\draw[line width=1pt, ->] (0,0)--(90:1.18);\n'
        '\\draw[line width=1pt, ->] (0,0)--(%d:0.85);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (90 - d2)
    noidungcauhoi = (
        'Trên mặt đồng hồ treo tường có $12$ vạch số chia mặt đồng hồ thành $12$ khoảng bằng nhau (mỗi khoảng ứng với góc $30^\\circ$). Hình vẽ dưới đây minh họa mặt đồng hồ lúc $%d$ giờ đúng.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc tạo bởi kim giờ và kim phút tại các thời điểm: $%d$ giờ đúng, $3$ giờ đúng, $%d$ giờ đúng và $6$ giờ đúng; sau đó phân loại từng góc vừa tìm được.\n'
        '\\item Khi đồng hồ chỉ $12$ giờ đúng thì hai kim tạo thành góc gì (số đo bằng bao nhiêu)? Tìm thêm một thời điểm giờ đúng trong buổi chiều ($13$ giờ đến $23$ giờ) mà hai kim tạo thành góc vuông.\n'
        '\\end{enumEX}'
    ) % (hr2, tikz, hr1, hr2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đo và phân loại góc tại các thời điểm:\\\\\n'
        '- Lúc $%d$ giờ đúng: $%d \\cdot 30^\\circ = %d^\\circ$ (góc nhọn);\\\\\n'
        '- Lúc $3$ giờ đúng: $3 \\cdot 30^\\circ = 90^\\circ$ (góc vuông);\\\\\n'
        '- Lúc $%d$ giờ đúng: $%d \\cdot 30^\\circ = %d^\\circ$ (góc tù);\\\\\n'
        '- Lúc $6$ giờ đúng: $6 \\cdot 30^\\circ = 180^\\circ$ (góc bẹt).\n'
        '\\item Lúc $12$ giờ đúng, hai kim trùng nhau tại vạch số $12$ nên tạo thành góc không (số đo bằng $0^\\circ$).\\\\\n'
        'Trong buổi chiều, hai kim tạo thành góc vuông ($90^\\circ$) vào lúc $15$ giờ đúng (tức $3$ giờ chiều) hoặc $21$ giờ đúng (tức $9$ giờ tối).\n'
        '\\end{enumEX}'
    ) % (hr1, hr1, d1, hr2, hr2, d2)
    return _p4_wrap(noidungcauhoi, loigiai)
