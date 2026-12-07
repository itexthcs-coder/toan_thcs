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

def bt_dang19_p4_b4_c4_hh7(self):
    # Dạng 19: Thực tế - Hai cột trụ cáp treo và dây cáp giằng chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cao = random.randint(18, 30)
        kc_ac = 2 * random.randint(25, 45)
        hc = kc_ac // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (D) at (6,3);\n'
            '\\coordinate (E) at (3,1.5);\n'
            '\\coordinate (H) at (3,0);\n'
            '\\draw[line width=1pt] (A)--(C) (A)--(B) (C)--(D);\n'
            '\\draw[line width=1pt] (B)--(C) (A)--(D);\n'
            '\\draw[line width=1pt, dashed] (E)--(H);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] (6,0.25)--(5.75,0.25)--(5.75,0);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Hai trụ thép $AB$ và $CD$ có chiều cao bằng nhau ($AB = CD = %s\\text{ m}$) được dựng thẳng đứng trên mặt đất phẳng tại hai vị trí $A$ và $C$ cách nhau $%s\\text{ m}$. '
            'Người ta căng hai dây cáp thẳng nối từ đỉnh $B$ của trụ thứ nhất tới chân $C$ của trụ thứ hai, và từ đỉnh $D$ của trụ thứ hai tới chân $A$ của trụ thứ nhất. '
            'Hai dây cáp cắt nhau tại điểm $E$. Hạ $EH \\perp AC$ tại $H$.\\* '
            'a) Chứng minh hai dây cáp $BC$ và $AD$ có chiều dài bằng nhau và tạo với mặt đất hai góc nghiêng bằng nhau.\\* '
            'b) Chứng minh $H$ là trung điểm của đoạn thẳng $AC$ và tính khoảng cách từ điểm $H$ đến chân mỗi trụ.'
            '%s'
            % (cao, kc_ac, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta BAC$ và $\\Delta DCA$ & $\\widehat{BAC} = \\widehat{DCA} = 90^\\circ$; $AB = CD = %s\\text{ m}$; $AC$ chung & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta EHA$ và $\\Delta EHC$ & $\\widehat{EHA} = \\widehat{EHC} = 90^\\circ$; $EA = EC$; $EH$ chung & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì hai trụ dựng thẳng đứng trên mặt đất $AC$ nên $\\widehat{BAC} = \\widehat{DCA} = 90^\\circ$.\\* '
            'Xét hai tam giác vuông $\\Delta BAC$ (vuông tại $A$) và $\\Delta DCA$ (vuông tại $C$), ta có:\\* '
            '$AB = CD = %s\\text{ m}$ (giả thiết);\\* '
            '$AC = %s\\text{ m}$ là cạnh góc vuông chung.\\* '
            'Vậy $\\Delta BAC = \\Delta DCA$ (hai cạnh góc vuông).\\* '
            'Suy ra $BC = AD$ (hai dây cáp dài bằng nhau) và $\\widehat{BCA} = \\widehat{DAC}$ (hai góc nghiêng tạo với mặt đất bằng nhau).\n'
            '\\item Vì $\\widehat{EAC} = \\widehat{ECA}$ nên $\\Delta EAC$ cân tại $E$, suy ra $EA = EC$.\\* '
            'Xét hai tam giác vuông $\\Delta EHA$ và $\\Delta EHC$ (cùng vuông tại $H$), ta có: $EA = EC$ (cạnh huyền) và $EH$ là cạnh góc vuông chung.\\* '
            'Vậy $\\Delta EHA = \\Delta EHC$ (cạnh huyền -- cạnh góc vuông), suy ra $HA = HC$.\\* '
            'Do đó $H$ là trung điểm của $AC$ và $HA = HC = \\dfrac{%s}{2} = %s\\text{ m}$.\n'
            '\\end{enumEX}'
            % (cao, cao, kc_ac, kc_ac, hc)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
