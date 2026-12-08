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

def bt_dang10_p2_b5_c4_hh7(self):
    # Dạng 10: Kéo dài hai cạnh bên của tam giác cân
    ab_len = random.randint(5, 10)
    bd_len = random.randint(2, 5)
    ad_len = ab_len + bd_len
    goc_B = random.choice([50, 55, 60, 65, 70, 75])

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (2,3.5);\n"
        "\\coordinate (B) at (0.8,1.5);\n"
        "\\coordinate (C) at (3.2,1.5);\n"
        "\\coordinate (D) at (0,0.17);\n"
        "\\coordinate (E) at (4,0.17);\n"
        "\\draw[line width=1pt] (A)--(D)--(E)--cycle (B)--(C);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below left] {$D$};\n"
        "\\fill (E) circle (1pt) node[below right] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho tam giác $ABC$ cân tại $A$ có $AB = %s\\text{ cm}$ và $\\widehat{ABC} = %s^\\circ$. Trên tia đối của tia $BA$ lấy điểm $D$, trên tia đối của tia $CA$ lấy điểm $E$ sao cho $BD = CE = %s\\text{ cm}$.\\\\\n%s"
        % (ab_len, goc_B, bd_len, tikz)
    )

    nb_da_1_d = "\\True Độ dài đoạn thẳng $AD$ bằng $%s\\text{ cm}$" % ad_len
    nb_da_1_s = "Độ dài đoạn thẳng $AD$ bằng $%s\\text{ cm}$" % (ad_len + 2)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Vì $D$ nằm trên tia đối của tia $BA$ nên điểm $B$ nằm giữa hai điểm $A$ và $D$.\\\\ "
        "Do đó $AD = AB + BD = %s + %s = %s\\text{ cm}$."
        % (ab_len, bd_len, ad_len)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = "\\True Tam giác $ADE$ là tam giác cân tại đỉnh $A$"
    th_da_1_s = "Tam giác $ADE$ là tam giác cân tại đỉnh $D$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Vì tam giác $ABC$ cân tại $A$ nên $AC = AB = %s\\text{ cm}$. Suy ra $AE = AC + CE = %s + %s = %s\\text{ cm}$.\\\\ "
        "Xét tam giác $ADE$ có $AD = AE = %s\\text{ cm}$ nên tam giác $ADE$ cân tại đỉnh $A$."
        % (ab_len, ab_len, bd_len, ad_len, ad_len)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = "\\True Số đo góc $\\widehat{ADE}$ bằng $%s^\\circ$" % goc_B
    vd_da_1_s = "Số đo góc $\\widehat{ADE}$ bằng $%s^\\circ$" % (180 - 2 * goc_B)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        "Hai tam giác cân $ABC$ và $ADE$ có chung góc ở đỉnh $\\widehat{A}$ nên hai góc ở đáy của chúng bằng nhau: $\\widehat{ADE} = \\dfrac{180^\\circ - \\widehat{A}}{2} = \\widehat{ABC} = %s^\\circ$."
        % goc_B
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = "\\True Đường thẳng qua $A$ vuông góc với $BC$ cũng là đường trung trực của đoạn thẳng $DE$"
    vdc_da_1_s = "Đường thẳng qua $A$ vuông góc với $BC$ không vuông góc với $DE$"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì $\\widehat{ABC} = \\widehat{ADE}$ ở vị trí đồng vị nên $BC // DE$. Đường thẳng qua $A$ vuông góc với $BC$ nên cũng vuông góc với $DE$.\\\\ "
        "Mặt khác $AD = AE$ nên điểm $A$ thuộc đường trung trực của $DE$. Đường thẳng qua $A$ vuông góc với $DE$ chính là đường trung trực của đoạn thẳng $DE$."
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
