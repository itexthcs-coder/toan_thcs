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

def bt_dang18_p4_b4_c4_hh7(self):
    # Dạng 18: Thực tế - Phản xạ ánh sáng trên hai gương phẳng vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.randint(15, 35)
        goc_toi = random.choice([30, 35, 40])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (3,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (K) at (1.5,1.5);\n'
            '\\coordinate (I) at (4.5,1.5);\n'
            '\\coordinate (Z) at (1.5,4.5);\n'
            '\\draw[line width=1pt] (O)--(5.2,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (O)--(0,5.2) node[left] {$y$};\n'
            '\\draw[line width=1pt, ->] (I)--(A);\n'
            '\\draw[line width=1pt, ->] (A)--(B);\n'
            '\\draw[line width=1pt, ->] (B)--(Z);\n'
            '\\draw[line width=1pt, dashed] (O)--(2.5,2.5) node[above right] {$m$};\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\fill (Z) circle (1pt) node[above right] {$z$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Hai gương phẳng $Gx$ và $Gy$ được đặt vuông góc với nhau tại $O$. Một tia sáng $IA$ chiếu tới gương $Gx$ tại điểm $A$ cách $O$ một khoảng $OA = %s\\text{ cm}$, '
            'phản xạ theo đường $AB$ tới gương $Gy$ tại điểm $B$, rồi tiếp tục phản xạ theo tia $Bz$. '
            'Theo định luật phản xạ ánh sáng, góc tạo bởi tia tới và mặt gương bằng góc tạo bởi tia phản xạ và mặt gương ($\\widehat{xAI} = \\widehat{OAB} = %s^\\circ$ và $\\widehat{OBA} = \\widehat{yBz}$).\\* '
            'a) Kẻ tia phân giác $Om$ của góc vuông $xOy$, cắt đoạn thẳng $AB$ tại $K$. Trong trường hợp $OA = OB = %s\\text{ cm}$, hãy chứng minh $Om \\perp AB$ và $K$ là trung điểm của $AB$.\\* '
            'b) Chứng minh rằng với mọi góc tới nhọn, tia tới ban đầu ($IA$) và tia phản xạ cuối cùng ($Bz$) luôn song song với nhau nhưng ngược chiều.'
            '%s'
            % (oa, goc_toi, oa, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Kết luận} \\\\ \n'
            '\\hline\n'
            '$\\Delta OAK$ và $\\Delta OBK$ & $OA = OB = %s\\text{ cm}$; $\\widehat{AOK} = \\widehat{BOK} = 45^\\circ$; $OK$ chung & $\\Delta OAK = \\Delta OBK$ (c.g.c) \\\\ \n'
            '\\hline\n'
            '$\\Delta OAB$ (vuông tại $O$) & $\\widehat{OAB} + \\widehat{OBA} = 90^\\circ$ & $\\widehat{IAB} + \\widehat{ABz} = 180^\\circ$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $Om$ là tia phân giác của $\\widehat{xOy} = 90^\\circ$ nên $\\widehat{AOK} = \\widehat{BOK} = 45^\\circ$.\\* '
            'Xét $\\Delta OAK$ và $\\Delta OBK$, ta có: $OA = OB = %s\\text{ cm}$, $\\widehat{AOK} = \\widehat{BOK} = 45^\\circ$, $OK$ là cạnh chung.\\* '
            'Vậy $\\Delta OAK = \\Delta OBK$ (c.g.c), suy ra $KA = KB$ và $\\widehat{OKA} = \\widehat{OKB}$.\\* '
            'Mà $\\widehat{OKA} + \\widehat{OKB} = 180^\\circ$ nên $\\widehat{OKA} = \\widehat{OKB} = 90^\\circ$.\\* '
            'Do đó $Om \\perp AB$ và $K$ là trung điểm của đoạn thẳng $AB$.\n'
            '\\item Trong tam giác vuông $\\Delta AOB$ vuông tại $O$, ta có $\\widehat{OAB} + \\widehat{OBA} = 90^\\circ$.\\* '
            'Theo định luật phản xạ ánh sáng: $\\widehat{xAI} = \\widehat{OAB}$ và $\\widehat{yBz} = \\widehat{OBA}$.\\* '
            'Ta có: $\\widehat{IAB} = 180^\\circ - (\\widehat{xAI} + \\widehat{OAB}) = 180^\\circ - 2\\widehat{OAB}$.\\* '
            'Tương tự: $\\widehat{ABz} = 180^\\circ - (\\widehat{yBz} + \\widehat{OBA}) = 180^\\circ - 2\\widehat{OBA}$.\\* '
            'Cộng vế theo vế ta được: $\\widehat{IAB} + \\widehat{ABz} = 360^\\circ - 2(\\widehat{OAB} + \\widehat{OBA}) = 360^\\circ - 2 \\cdot 90^\\circ = 180^\\circ$.\\* '
            'Vì $\\widehat{IAB}$ và $\\widehat{ABz}$ là hai góc trong cùng phía bù nhau nên tia tới $IA$ song song với tia phản xạ $Bz$ (và hai tia hướng ngược chiều nhau).\n'
            '\\end{enumEX}'
            % (oa, oa)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
