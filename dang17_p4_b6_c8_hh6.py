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


def bt_dang17_p4_b6_c8_hh6(self):
    ang_wall = random.choice([12, 18, 22, 25])
    ang_ground = 90 - ang_wall
    ang_out = 180 - ang_ground
    diff = abs(ang_ground - 75)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (O) at (1.5,0);\n'
        '\\coordinate (X) at (2.8,0);\n'
        '\\coordinate (T) at (0,3.2);\n'
        '\\coordinate (Y) at (0,2.7);\n'
        '\\draw[line width=1pt] (H)--(X);\n'
        '\\draw[line width=1pt] (H)--(T);\n'
        '\\draw[line width=1pt] (0,0.28)--(0.28,0.28)--(0.28,0);\n'
        '\\draw[line width=1pt] (O)--(Y);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\fill (Y) circle (1pt) node[left] {$A$};\n'
        '\\node[right] at (X) {$x$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    action_txt = ('nâng dốc thang lên thêm' if ang_ground < 75 else 'hạ bớt độ dốc của thang xuống')
    noidungcauhoi = (
        'Một chiếc thang $OA$ đặt dựa vào bức tường thẳng đứng $HA$ (tường vuông góc với mặt đất tại $H$ như hình vẽ), chân thang đặt tại $O$ và tia $Ox$ hướng ra ngoài. Biết góc hợp bởi thang và bức tường là $\\widehat{HAO} = %d^\\circ$ và tổng hai góc nhọn $\\widehat{HAO} + \\widehat{HOA} = 90^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc nghiêng $\\widehat{HOA}$ giữa thang với mặt đất phía tường và góc $\\widehat{xOA}$ hướng ra ngoài, đồng thời cho biết mỗi góc thuộc loại nào.\n'
        '\\item Biết góc nghiêng $\\widehat{HOA}$ đảm bảo an toàn khi đặt thang là khoảng $75^\\circ$. Hỏi chiếc thang ở vị trí trên có chênh lệch bao nhiêu độ so với chuẩn an toàn và người thợ cần điều chỉnh thế nào để đạt góc an toàn $75^\\circ$?\n'
        '\\end{enumEX}'
    ) % (ang_wall, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì tường vuông góc mặt đất nên $\\widehat{HOA} = 90^\\circ - %d^\\circ = %d^\\circ$ (góc nhọn).\\\\\n'
        'Vì $OH$ và $Ox$ là hai tia đối nhau nên $\\widehat{xOA} = 180^\\circ - %d^\\circ = %d^\\circ$ (góc tù).\n'
        '\\item Độ chênh lệch so với góc an toàn $75^\\circ$ là: $|%d^\\circ - 75^\\circ| = %d^\\circ$.\\\\\n'
        'Để chiếc thang đạt góc chuẩn an toàn $75^\\circ$, người thợ cần %s một góc đúng $%d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (ang_wall, ang_ground, ang_ground, ang_out, ang_ground, diff, action_txt, diff)
    return _p4_wrap(noidungcauhoi, loigiai)
