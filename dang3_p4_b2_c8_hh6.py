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
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang3_p4_b2_c8_hh6(self):
    pts = random.choice([['A', 'B', 'C', 'D'], ['M', 'N', 'P', 'Q'], ['E', 'F', 'G', 'H']])
    pA, pB, pC, pD = pts
    k = random.choice([7, 8, 9, 10, 12, 15])
    total_rays = 2 * k
    two_pt_rays = 2 * (k - 1)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy $4$ điểm phân biệt $%s, %s, %s, %s$ theo thứ tự từ phía $x$ sang phía $y$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê đầy đủ tất cả các tia phân biệt trên đường thẳng $xy$ có gốc là một trong $4$ điểm đã cho (chỉ rõ mỗi tia còn có những tên gọi khác nào dựa vào các điểm còn lại trên hình) và chỉ ra $4$ cặp tia đối nhau tương ứng.\n'
        '\\item Mở rộng: Nếu trên đường thẳng $xy$ lấy $%d$ điểm phân biệt, hỏi có tất cả bao nhiêu tia phân biệt nằm trên $xy$ có gốc tại các điểm đó, và có bao nhiêu tia phân biệt đi qua ít nhất hai điểm trong $%d$ điểm đã cho?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, k, k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên đường thẳng $xy$, mỗi điểm tạo thành $2$ tia đối nhau phân biệt nên từ $4$ điểm ta có tất cả $8$ tia phân biệt gồm:\n'
        '\\begin{itemize}\n'
        '\\item Gốc $%s$: tia $%sx$ và tia $%sy$ (còn gọi là tia $%s%s$, $%s%s$, $%s%s$).\n'
        '\\item Gốc $%s$: tia $%sx$ (còn gọi là tia $%s%s$) và tia $%sy$ (còn gọi là tia $%s%s$, $%s%s$).\n'
        '\\item Gốc $%s$: tia $%sx$ (còn gọi là tia $%s%s$, $%s%s$) và tia $%sy$ (còn gọi là tia $%s%s$).\n'
        '\\item Gốc $%s$: tia $%sx$ (còn gọi là tia $%s%s$, $%s%s$, $%s%s$) và tia $%sy$.\n'
        '\\end{itemize}\n'
        'Bốn cặp tia đối nhau tương ứng là: $(%sx, %sy)$, $(%sx, %sy)$, $(%sx, %sy)$ và $(%sx, %sy)$.\n'
        '\\item Với $%d$ điểm phân biệt trên đường thẳng $xy$:\n'
        '\\begin{itemize}\n'
        '\\item Mỗi điểm là gốc của $2$ tia đối nhau trên $xy$, và hai tia có gốc khác nhau thì luôn phân biệt, nên có tất cả $2 \\cdot %d = %d$ (tia phân biệt).\n'
        '\\item Để tia đi qua ít nhất hai điểm trong $%d$ điểm đã cho thì ngoài gốc tia, trên tia đó phải chứa ít nhất $1$ điểm khác trong nhóm. Hai tia hướng ra hai đầu mút ($x$ của điểm đầu tiên và $y$ của điểm cuối cùng) không chứa thêm điểm nào trong $%d$ điểm, nên số tia đi qua ít nhất hai điểm là: $%d - 2 = %d$ (tia).\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (pA, pA, pA, pA, pB, pA, pC, pA, pD, pB, pB, pB, pA, pB, pB, pC, pB, pD, pC, pC, pC, pB, pC, pA, pC, pC, pD, pD, pD, pD, pC, pD, pB, pD, pA, pD, pA, pA, pB, pB, pC, pC, pD, pD, k, k, total_rays, k, k, total_rays, two_pt_rays)
    return _p4_wrap(noidungcauhoi, loigiai)
