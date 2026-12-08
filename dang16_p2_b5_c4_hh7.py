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
### CÔNG CỤ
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p2_b5_c4_hh7(self):
    # Dạng 16 (Thực tế): Thước thăng bằng chữ A và dây dọi trong xây dựng
    goc_A = random.choice([40, 44, 50, 56, 60, 70, 80])
    goc_ADE = (180 - goc_A) // 2

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4,0);\n"
        "\\coordinate (A) at (2,3.6);\n"
        "\\coordinate (D) at ($(A)!0.55!(B)$);\n"
        "\\coordinate (E) at ($(A)!0.55!(C)$);\n"
        "\\coordinate (M) at ($(D)!0.5!(E)$);\n"
        "\\coordinate (F) at (2,0.5);\n"
        "\\draw[line width=1pt] (B)--(A)--(C) (D)--(E);\n"
        "\\draw[line width=1pt, dashed] (A)--(F);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[left] {$D$};\n"
        "\\fill (E) circle (1pt) node[right] {$E$};\n"
        "\\fill (M) circle (1pt) node[below right] {$M$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Trong xây dựng, người thợ dùng thước thăng bằng chữ $A$ gồm hai thanh gỗ $AB = AC$, thanh ngang $DE$ gắn cố định sao cho $AD = AE$, góc ở đỉnh $\\widehat{A} = %s^\\circ$. Tại đỉnh $A$ treo một sợi dây dọi thẳng đứng cắt thanh ngang $DE$ tại $M$.\\\\\n%s"
        % (goc_A, tikz)
    )

    nb_da_1_d = "\\True Khung gỗ $ADE$ có dạng một tam giác cân tại đỉnh $A$"
    nb_da_1_s = "Khung gỗ $ADE$ có dạng một tam giác vuông"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Vì hai đoạn thanh gỗ $AD = AE$ nên tam giác $ADE$ là tam giác cân tại đỉnh $A$."
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = "\\True Khi thanh ngang $DE$ nằm thăng bằng (vuông góc với dây dọi), $M$ là trung điểm của thanh ngang $DE$"
    th_da_1_s = "Khi thanh ngang $DE$ nằm thăng bằng, dây dọi chia thanh $DE$ thành hai phần không bằng nhau"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Khi dây dọi vuông góc với $DE$ tại $M$, xét hai tam giác vuông $AMD$ và $AME$ có $AD = AE$ và $AM$ chung nên $\\Delta AMD = \\Delta AME$ (cạnh huyền - cạnh góc vuông).\\\\ "
        "Suy ra $MD = ME$, hay $M$ là trung điểm của thanh ngang $DE$."
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = "\\True Đường thẳng chứa dây dọi lúc thăng bằng chính là đường trung trực của đoạn thẳng $DE$"
    vd_da_1_s = "Đường thẳng chứa dây dọi lúc thăng bằng không phải là đường trung trực của $DE$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        "Vì dây dọi vuông góc với $DE$ tại trung điểm $M$ của $DE$ nên đường thẳng chứa dây dọi chính là đường trung trực của đoạn thẳng $DE$."
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = "\\True Góc tạo bởi thanh bên $AB$ và thanh ngang $DE$ bằng $%s^\\circ$" % goc_ADE
    vdc_da_1_s = "Góc tạo bởi thanh bên $AB$ và thanh ngang $DE$ bằng $%s^\\circ$" % (goc_ADE + 5)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì tam giác $ADE$ cân tại $A$ nên góc ở đáy $\\widehat{ADE} = \\dfrac{180^\\circ - \\widehat{A}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$."
        % (goc_A, goc_ADE)
    )
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
