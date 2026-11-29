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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang1_p2_b1_c10_hh8(self):
    # Dạng 1: Khai triển hình chóp tam giác đều từ tam giác đều lớn
    a_lon = random.choice([8, 10, 12, 14, 16, 18, 20])
    a_nho = a_lon // 2
    tong_canh = 6 * a_nho

    noidungcauhoi = ('''Một tấm bìa phẳng có dạng một tam giác đều lớn $ABC$ cạnh $%s\\text{ cm}$. Người ta nối trung điểm $M, N, P$ của các cạnh tam giác đó để chia tấm bìa thành $4$ tam giác đều nhỏ bằng nhau, sau đó gấp theo các đường nối $MN, NP, PM$ để tạo thành một hình chóp tam giác đều khép kín (tứ diện đều).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4,0);
\\coordinate (C) at (2,3.464);
\\coordinate (M) at ($(A)!0.5!(B)$);
\\coordinate (N) at ($(B)!0.5!(C)$);
\\coordinate (P) at ($(C)!0.5!(A)$);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt, dashed] (M)--(N)--(P)--cycle;
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\fill (C) circle (1pt) node[above] {$C$};
\\fill (M) circle (1pt) node[below] {$M$};
\\fill (N) circle (1pt) node[right] {$N$};
\\fill (P) circle (1pt) node[left] {$P$};
\\end{tikzpicture}
\\end{center}''' % (a_lon))

    da1_d = '\\True Độ dài cạnh đáy của hình chóp tam giác đều tạo thành là $%s\\text{ cm}$' % (a_nho)
    da1_s = 'Độ dài cạnh đáy của hình chóp tam giác đều tạo thành là $%s\\text{ cm}$' % (a_lon)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Vì $M, N, P$ là trung điểm các cạnh của tam giác đều $ABC$ cạnh $%s\\text{ cm}$ nên độ dài mỗi đường trung bình $MN = NP = PM = \\dfrac{%s}{2} = %s\\text{ cm}$. Khi gấp lại, mỗi cạnh của hình chóp tam giác đều đều bằng $%s\\text{ cm}$.''' % (a_lon, a_lon, a_nho, a_nho))

    da2_d = '\\True Các mặt bên của hình chóp tam giác đều này đều là các tam giác đều'
    da2_s = 'Các mặt bên của hình chóp tam giác đều này là các tam giác cân nhưng không phải tam giác đều'
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Tấm bìa được chia thành $4$ tam giác đều nhỏ bằng nhau có cạnh $%s\\text{ cm}$ nên mặt đáy và $3$ mặt bên của hình chóp đều là các tam giác đều.''' % (a_nho))

    da3_d = '\\True Tổng độ dài tất cả các cạnh của hình chóp tam giác đều bằng $%s\\text{ cm}$' % (tong_canh)
    da3_s = 'Tổng độ dài tất cả các cạnh của hình chóp tam giác đều bằng $%s\\text{ cm}$' % (4 * a_nho)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Hình chóp tam giác đều có tất cả $6$ cạnh (gồm $3$ cạnh đáy và $3$ cạnh bên), mỗi cạnh dài $%s\\text{ cm}$ nên tổng độ dài tất cả các cạnh là $6 \\cdot %s = %s\\text{ cm}$.''' % (a_nho, a_nho, tong_canh))

    da4_d = '\\True Diện tích xung quanh của hình chóp gấp $3$ lần diện tích mặt đáy'
    da4_s = 'Diện tích xung quanh của hình chóp gấp $4$ lần diện tích mặt đáy'
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Vì $3$ mặt bên và $1$ mặt đáy là $4$ tam giác đều bằng nhau nên diện tích xung quanh (tổng diện tích $3$ mặt bên) gấp $3$ lần diện tích mặt đáy.''')

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        da_1 = random.choice([da1_d, da1_s])
        da_2 = random.choice([da2_d, da2_s])
        da_3 = random.choice([da3_d, da3_s])
        da_4 = random.choice([da4_d, da4_s])
        answers = [da_1, da_2, da_3, da_4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    list_1 = [da_1, da_2, da_3, da_4]
    list_2 = [lg_1, lg_2, lg_3, lg_4]
    combined = list(zip(list_1, list_2))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
